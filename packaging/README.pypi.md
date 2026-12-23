<p align="center">
  <a href="https://sparehash.com"><img src="https://raw.githubusercontent.com/Sparehash/sparehash-cli/main/.github/logo.png" alt="SpareHash" width="280"></a>
</p>

<p align="center"><strong>Opt-in SpareHash miner for servers and headless machines: mines Monero with spare CPU and pays you. Nothing runs until you pair it with your own account.</strong></p>

<p align="center">
  <a href="https://pypi.org/project/sparehash-cli/"><img src="https://img.shields.io/pypi/v/sparehash-cli.svg" alt="PyPI"></a>
  <a href="https://github.com/Sparehash/sparehash-cli/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-SpareHash%20Terms-blue.svg" alt="License"></a>
</p>

## Install

```sh
pipx install sparehash-cli
# or
pip install sparehash-cli
# or run it without installing
pipx run sparehash-cli version
```

Published on [PyPI](https://pypi.org/project/sparehash-cli/). Also available as [GitHub Releases](https://github.com/Sparehash/sparehash-cli/releases/latest) binaries, a [Docker image](https://github.com/orgs/Sparehash/packages/container/package/sparehash-cli) and on [npm](https://www.npmjs.com/package/@sparehash/cli).

## Quick start

```sh
sparehash-cli pair --accept-terms SH-XXXX-XXXX   # code from Dashboard → Devices
sparehash-cli run                                # mine in the foreground (Ctrl-C to stop)
sparehash-cli status                             # JSON: account, status, hashrate, earnings
sparehash-cli unpair
sparehash-cli retry-engine                       # after security software removed the mining engine
```

Running `sparehash-cli` with no arguments only prints the usage text. Nothing mines, and nothing connects to the network, until you pair the machine with your own SpareHash account (`pair --accept-terms`) and start `run`. Options: `--cpu 25|50|75`, `--always` or `--idle-only`, `--name`, `--data-dir`.

## What is in this package

Platform wheels for Linux (glibc and musl) and Windows with an x86-64 processor and for macOS 12 or later (Intel and Apple Silicon). ARM Linux and ARM Windows are not supported, because there is no mining engine for them; there pip installs a small package that only says so. Each platform wheel holds the prebuilt binary, the same file as [GitHub Release v__VERSION__](https://github.com/Sparehash/sparehash-cli/releases/tag/v__VERSION__), and a tiny Python entry point (`sparehash-cli`) that starts it. This is a binary-only package: there is no source distribution (sdist), There are no install scripts, and the entry point makes no network calls.

## Links

- PyPI: <https://pypi.org/project/sparehash-cli/>
- npm: <https://www.npmjs.com/package/@sparehash/cli>
- Releases: <https://github.com/Sparehash/sparehash-cli/releases> · Changelog: [CHANGELOG.md](https://github.com/Sparehash/sparehash-cli/blob/main/CHANGELOG.md)
- Docker image: <https://github.com/orgs/Sparehash/packages/container/package/sparehash-cli>
- Desktop app: <https://github.com/Sparehash/sparehash-desktop>
- Docs: <https://sparehash.com/docs/headless>
- Website: <https://sparehash.com>
- Issues: <https://github.com/Sparehash/sparehash-cli/issues>
- Support: support@sparehash.com

## Licence notices

SpareHash is provided under the [Terms of Service](https://sparehash.com/terms) (see `LICENSE`). Licence texts for the third-party components it bundles, including the written offers of corresponding source code they require, ship in this package next to `LICENSE`.
