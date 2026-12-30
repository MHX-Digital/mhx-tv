# Governance

MHX TV is maintained by [MHX Digital](https://github.com/MHX-Digital). The maintainer listed in
[CODEOWNERS](.github/CODEOWNERS) reviews changes, decides scope and publishes releases.

## Decisions

Proposals happen in issues. The maintainer decides and records the reason in the issue or pull request.

## Branches and releases

- `test` is the integration branch; `main` is what releases are cut from. Both change only through pull requests
  with green CI, and reject force pushes and deletion.
- Versions follow [Semantic Versioning](https://semver.org/) and match `webos/appinfo.json`. Tags are `vX.Y.Z`.
- A release is tagged from `main` after the build was checked on a TV, and recorded in [CHANGELOG.md](CHANGELOG.md).
- To recover from a bad release, install the previous tag and revert through a pull request.

## Becoming a maintainer

Sustained, careful contributions may lead to an invitation.
