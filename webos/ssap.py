#!/usr/bin/env python3
"""Minimal LG SSAP (ThinQ remote) client, to probe what this TV allows over the network API.

    python3 webos/ssap.py 192.168.1.50 probe      # register (on-screen prompt) then test reads/controls
    python3 webos/ssap.py 192.168.1.50 toast "hi" # show a toast
    python3 webos/ssap.py 192.168.1.50 screenoff  # turn the screen off (sound stays)

Pairing: the TV shows a prompt the first time; accept it with the remote. The returned client-key is
saved to ~/.ssh/freemytv_ssap_<IP>.json so later runs don't prompt. No login, no cloud. Stdlib only
(no external deps): a tiny WebSocket over TLS to wss://<ip>:3001.
"""
import json
import os
import socket
import ssl
import struct
import sys
import base64
import hashlib

KEY_FILE = lambda ip: os.path.join(os.path.expanduser('~'), '.ssh', 'freemytv_ssap_' + ip.replace('.', '_') + '.json')

HELLO = {
    "type": "register",
    "id": "register_0",
    "payload": {
        "forcePairing": False,
        "pairingType": "PROMPT",
        "manifest": {
            "manifestVersion": 1,
            "appVersion": "1.1",
            "signed": {"created": "20260101", "appId": "io.freemytv", "vendorId": "io.freemytv",
                        "localizedAppNames": {"": "Free My TV"}, "localizedVendorNames": {"": "Free My TV"},
                        "permissions": ["TEST_SECURE", "CONTROL_INPUT_TEXT", "CONTROL_MOUSE_AND_KEYBOARD",
                                          "READ_INSTALLED_APPS", "READ_LGE_SDX", "READ_NOTIFICATIONS",
                                          "SEARCH", "WRITE_SETTINGS", "WRITE_NOTIFICATION_ALERT",
                                          "CONTROL_POWER", "READ_CURRENT_CHANNEL", "READ_RUNNING_APPS",
                                          "READ_UPDATE_INFO", "UPDATE_FROM_REMOTE_APP",
                                          "READ_TV_CURRENT_TIME", "ADD_LAUNCHER_CHANNEL",
                                          "SET_CHANNEL_SKIP", "CONTROL_CHANNEL_BLOCK", "DELETE_SELECT",
                                          "CONTROL_DISPLAY", "CONTROL_AUDIO", "CONTROL_TV_SCREEN",
                                          "CONTROL_TV_POWER", "STB_INTERNAL_CONNECTION"],
                        "serial": "freemytv"},
            "permissions": ["LAUNCH", "LAUNCH_WEBAPP", "APP_TO_APP", "CLOSE", "CONTROL_AUDIO",
                             "CONTROL_DISPLAY", "CONTROL_INPUT_JOYSTICK", "CONTROL_INPUT_MEDIA_RECORDING",
                             "CONTROL_INPUT_MEDIA_PLAYBACK", "CONTROL_INPUT_TV", "CONTROL_POWER",
                             "READ_APP_STATUS", "READ_CURRENT_CHANNEL", "READ_INPUT_DEVICE_LIST",
                             "READ_NETWORK_STATE", "READ_RUNNING_APPS", "READ_TV_CHANNEL_LIST",
                             "WRITE_NOTIFICATION_TOAST", "READ_POWER_STATE", "READ_COUNTRY_INFO",
                             "READ_SETTINGS", "CONTROL_TV_SCREEN", "CONTROL_TV_STANBY",
                             "CONTROL_FAVORITE_GROUP", "CONTROL_USER_INFO", "CHECK_BLUETOOTH_DEVICE",
                             "CONTROL_BLUETOOTH", "CONTROL_TIMER_INFO", "STB_INTERNAL_CONNECTION",
                             "CONTROL_RECORDING", "READ_RECORDING_STATE", "WRITE_RECORDING_LIST",
                             "READ_RECORDING_LIST", "READ_RECORDING_SCHEDULE", "WRITE_RECORDING_SCHEDULE",
                             "READ_STORAGE_DEVICE_LIST", "READ_TV_PROGRAM_INFO", "CONTROL_BOX_CHANNEL",
                             "READ_TV_ACR_AUTH_TOKEN", "READ_TV_CONTENT_STATE", "READ_TV_CURRENT_TIME",
                             "ADD_LAUNCHER_CHANNEL", "SET_CHANNEL_SKIP", "CONTROL_CHANNEL_BLOCK",
                             "DELETE_SELECT", "READ_SETTINGS", "WRITE_SETTINGS"]
        }
    }
}


def ws_connect(ip):
    raw = socket.create_connection((ip, 3001), timeout=8)
    ctx = ssl._create_unverified_context()
    s = ctx.wrap_socket(raw, server_hostname=ip)
    key = base64.b64encode(os.urandom(16)).decode()
    req = ("GET / HTTP/1.1\r\nHost: %s:3001\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
           "Sec-WebSocket-Key: %s\r\nSec-WebSocket-Version: 13\r\n\r\n" % (ip, key))
    s.send(req.encode())
    resp = b""
    while b"\r\n\r\n" not in resp:
        resp += s.recv(1)
    if b"101" not in resp.split(b"\r\n")[0]:
        raise RuntimeError("websocket handshake failed: " + resp.split(b"\r\n")[0].decode(errors="replace"))
    return s


def ws_send(s, obj):
    data = json.dumps(obj).encode()
    hdr = bytearray([0x81])
    n = len(data)
    mask = os.urandom(4)
    if n < 126:
        hdr.append(0x80 | n)
    elif n < 65536:
        hdr.append(0x80 | 126); hdr += struct.pack(">H", n)
    else:
        hdr.append(0x80 | 127); hdr += struct.pack(">Q", n)
    hdr += mask
    masked = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
    s.send(bytes(hdr) + masked)


def _read(s, n):
    buf = b""
    while len(buf) < n:
        chunk = s.recv(n - len(buf))
        if not chunk:
            raise RuntimeError("socket closed")
        buf += chunk
    return buf


def ws_recv(s, timeout=10):
    """Return the next text message as parsed JSON, skipping control frames and joining fragments."""
    s.settimeout(timeout)
    payload = b""
    while True:
        b0 = _read(s, 1)[0]
        fin = b0 & 0x80
        opcode = b0 & 0x0f
        b1 = _read(s, 1)[0]
        masked = b1 & 0x80
        n = b1 & 0x7f
        if n == 126:
            n = struct.unpack(">H", _read(s, 2))[0]
        elif n == 127:
            n = struct.unpack(">Q", _read(s, 8))[0]
        mask = _read(s, 4) if masked else b""
        data = _read(s, n) if n else b""
        if masked and data:
            data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
        if opcode == 0x8:          # close
            return None
        if opcode == 0x9:          # ping -> pong, keep waiting
            continue
        if opcode == 0xA:          # pong
            continue
        payload += data
        if fin:
            if not payload:
                continue
            return json.loads(payload.decode(errors="replace"))
        # fragmented: keep reading continuation frames


def register(s, ip):
    kf = KEY_FILE(ip)
    hello = json.loads(json.dumps(HELLO))
    if os.path.exists(kf):
        with open(kf) as f:
            hello["payload"]["client-key"] = json.load(f).get("client-key")
    ws_send(s, hello)
    while True:
        msg = ws_recv(s, timeout=95)
        if not msg:
            raise RuntimeError("no response to register")
        if msg.get("type") == "response" and msg.get("payload", {}).get("pairingType"):
            print("Accept the prompt on the TV with the remote...", flush=True)
            continue
        if msg.get("type") == "registered":
            ck = msg["payload"].get("client-key")
            if ck:
                os.makedirs(os.path.dirname(kf), exist_ok=True)
                with open(kf, "w") as f:
                    json.dump({"client-key": ck}, f)
            return ck
        if msg.get("type") == "error":
            raise RuntimeError("register error: " + json.dumps(msg.get("payload", msg)))


def call(s, uri, payload=None, _id=[1]):
    _id[0] += 1
    rid = "req_%d" % _id[0]
    ws_send(s, {"type": "request", "id": rid, "uri": uri, "payload": payload or {}})
    for _ in range(6):
        msg = ws_recv(s, timeout=8)
        if msg and msg.get("id") == rid:
            return msg.get("payload", msg)
    return {"_timeout": True}


def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    ip, cmd = sys.argv[1], sys.argv[2]
    s = ws_connect(ip)
    register(s, ip)
    print("Paired.", flush=True)
    if cmd == "close":
        appid = sys.argv[3] if len(sys.argv) > 3 else "io.freemytv"
        print(json.dumps(call(s, "ssap://system.launcher/close", {"id": appid}), ensure_ascii=False))
    elif cmd == "launch":
        appid = sys.argv[3] if len(sys.argv) > 3 else "io.freemytv"
        print(json.dumps(call(s, "ssap://system.launcher/launch", {"id": appid}), ensure_ascii=False))
    elif cmd == "toast":
        print(json.dumps(call(s, "ssap://system.notifications/createToast", {"message": sys.argv[3]}), ensure_ascii=False))
    elif cmd == "fg":
        print(json.dumps(call(s, "ssap://com.webos.applicationManager/getForegroundAppInfo", {}), ensure_ascii=False))
    elif cmd == "screenoff":
        print(json.dumps(call(s, "ssap://com.webos.service.tvpower/power/turnOffScreen", {})))
    elif cmd == "getcat":
        cat = sys.argv[3]
        keys = sys.argv[4].split(",") if len(sys.argv) > 4 else []
        pl = {"category": cat}
        if keys:
            pl["keys"] = keys
        print(json.dumps(call(s, "ssap://settings/getSystemSettings", pl), ensure_ascii=False))
    elif cmd == "set":
        cat, key, val = sys.argv[3], sys.argv[4], sys.argv[5]
        try:
            val = json.loads(val)
        except ValueError:
            pass
        print(json.dumps(call(s, "ssap://settings/setSystemSettings",
                                {"category": cat, "settings": {key: val}}), ensure_ascii=False))
    elif cmd == "probe":
        tests = [
            ("system info", "ssap://system/getSystemInfo", {}),
            ("sw info", "ssap://com.webos.service.update/getCurrentSWInformation", {}),
            ("volume", "ssap://audio/getVolume", {}),
            ("apps", "ssap://com.webos.applicationManager/listLaunchPoints", {}),
            ("inputs", "ssap://tv/getExternalInputList", {}),
            ("picture mode read", "ssap://settings/getSystemSettings", {"category": "picture", "keys": ["pictureMode"]}),
            ("option read livePlus", "ssap://settings/getSystemSettings", {"category": "option", "keys": ["livePlus"]}),
            ("toast", "ssap://system.notifications/createToast", {"message": "Free My TV conectado"}),
        ]
        for name, uri, pl in tests:
            r = call(s, uri, pl)
            ok = r.get("returnValue") is True
            short = json.dumps(r, ensure_ascii=False)
            if len(short) > 240:
                short = short[:240] + "..."
            print("[%s] %s -> %s" % ("OK" if ok else "NO", name, short), flush=True)
    s.close()


if __name__ == "__main__":
    main()
