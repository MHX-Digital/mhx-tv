# Contributing

Thanks for helping. Please open an issue before large changes, new dependencies or new network destinations.

## Flow

1. Fork, and branch from `test`.
2. Open a pull request into `test`. The checks below must pass.
3. A maintainer advances `main` to `test` after running `tools/ci-local.sh`.

Commits and documentation are in English; messages use the imperative ("Add", "Fix"). Strings shown on screen go
through the catalogues (`tools/translate.py`).

## Checks

```bash
tools/check.sh web   # catalogues, tests, LG and Samsung packages, ES5 and old-TV CSS
```

On Windows, clone with `git -c core.autocrlf=false clone ...`: the catalogue check requires LF.

## Rules for TV code

- ES5 only; no CSS variables, grid or `backdrop-filter`.
- Animate only `transform` and `opacity`.
- Validate anything read from storage or a network answer.
- Say in the pull request whether you tested on a real TV, and which model.

Read [LESSONS.md](LESSONS.md) first. Never commit keys, passphrases, IP addresses of your network or
`config.properties`. Security reports follow [SECURITY.md](SECURITY.md).
