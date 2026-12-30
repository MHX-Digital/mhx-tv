# Security policy

## Supported versions

Only the latest release and the current `main` receive security fixes.

## Reporting a vulnerability

Use [private vulnerability reporting](https://github.com/MHX-Digital/mhx-tv/security/advisories/new). Do not open a public issue for a suspected
vulnerability. If that is unavailable, write to contato@mhxdigital.com without sensitive details and ask for a private channel.

Include the affected version or commit, the impact, and a minimal reproduction with synthetic data. Never send
Developer Mode passphrases, SSH keys, pairing keys, API keys or your `config.properties`.

We aim to acknowledge a report within 7 days. This is a volunteer project with no bug bounty.

## In scope

- the web app, the on-TV service (`webos/service/`) and its HTTPS allow-list;
- the installer, renewal and network control scripts (`webos/`);
- handling of keys and settings on the computer and the TV;
- the repository's workflows.

## Out of scope

LG, Samsung or Google platform vulnerabilities (report those to the vendor), third-party APIs, and testing on
devices you do not own or are not authorized to use.
