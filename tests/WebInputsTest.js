/*
 * LG's inputs (web/tv.js, TV.inputs): the MHX build lists the antenna (Live TV) only, whatever the TV's
 * getAllInputStatus answers. Run by tools/test-web.sh.
 */
'use strict';
var fs = require('fs'), path = require('path'), vm = require('vm');

/** TV.inputs on an LG whose getAllInputStatus answers `reply` (null: the call fails). */
function inputs(reply) {
  function Bridge() {}
  Bridge.prototype.call = function (uri) {
    var message = /getAllInputStatus$/.test(uri) && reply ? reply : {returnValue: false};
    if (this.onservicecallback) this.onservicecallback(JSON.stringify(message));
  };
  var window = {PalmServiceBridge: Bridge};
  var sandbox = {
    window: window,
    navigator: {userAgent: 'Mozilla/5.0 (Web0S; Linux/SmartTV) Chrome/53.0.2785.34', deviceMemory: 2},
    document: {documentElement: {className: ''}, hidden: false},
    setTimeout: setTimeout
  };
  var code = fs.readFileSync(path.join(__dirname, '..', 'web', 'tv.js'), 'utf8');
  vm.runInNewContext(code + '\nthis.TV = TV;', sandbox, {filename: 'web/tv.js'});
  var list = null;
  sandbox.TV.inputs(function (l) { list = l; });
  return list;
}

function port(n) {
  return {id: 'HDMI_' + n, label: 'HDMI ' + n, port: n, appId: 'com.webos.app.hdmi' + n, connected: true};
}

var failures = 0;
function expectOnlyLive(reply, label) {
  var list = inputs(reply);
  var got = list.map(function (x) { return x.key + (x.connected ? '' : ':off'); }).join(',');
  if (got === 'live') return;
  failures++;
  console.error('FAIL ' + label + ': got ' + got + ', want live');
}

expectOnlyLive({returnValue: true, devices: [port(1), port(2), port(3), port(4)]}, 'four HDMI devices reported');
expectOnlyLive({returnValue: true, devices: []}, 'no devices in the answer');
expectOnlyLive(null, 'the call fails');

if (failures) process.exit(1);
console.log('WebInputsTest: OK');
