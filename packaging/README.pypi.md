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
```

Running `sparehash-cli` with no arguments only prints the usage text. Nothing mines, and nothing connects to the network, until you pair the machine with your own SpareHash account (`pair --accept-terms`) and start `run`. Options: `--cpu 25|50|75`, `--always` or `--idle-only`, `--name`, `--data-dir`.

## What is in this package

Platform wheels for Linux (glibc and musl, x86-64 and ARM64), macOS (Intel and Apple Silicon) and Windows (x86-64 and ARM64). Each wheel holds the prebuilt binary, the same file as [GitHub Release v0.1.1](https://github.com/Sparehash/sparehash-cli/releases/tag/v0.1.1) (checksums in `SHA256SUMS`), and a tiny Python entry point (`sparehash-cli`) that starts it. This is a binary-only package: there is no source distribution (sdist), so `pip` needs a matching wheel. Other platforms can use the [GitHub Releases](https://github.com/Sparehash/sparehash-cli/releases/latest) or the Docker image. There are no install scripts, and the entry point makes no network calls.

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

SpareHash is provided under the [Terms of Service](https://sparehash.com/terms) (see `LICENSE`). It runs the open-source **XMRig** miner (GPL-3.0) as a separate process. The licence text and the written offer of corresponding source code are in `XMRIG-GPL-3.0.txt`; the source of the pinned release is at <https://github.com/xmrig/xmrig/releases/tag/v6.22.2>.
