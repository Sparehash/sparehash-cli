<p align="center">
  <a href="https://sparehash.com"><img src="https://raw.githubusercontent.com/Sparehash/sparehash-cli/main/.github/logo.png" alt="SpareHash" width="280"></a>
</p>

<p align="center"><strong>Opt-in SpareHash miner for servers and headless machines: mines Monero with spare CPU and pays you. Nothing runs until you pair it with your own account.</strong></p>

<p align="center">
  <a href="https://www.npmjs.com/package/@sparehash/cli"><img src="https://img.shields.io/npm/v/@sparehash/cli.svg" alt="npm"></a>
  <a href="https://github.com/Sparehash/sparehash-cli/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-SpareHash%20Terms-blue.svg" alt="License"></a>
</p>

## Install

```sh
npm install -g @sparehash/cli
# or run it without installing
npx @sparehash/cli version
```

Published on [npm](https://www.npmjs.com/package/@sparehash/cli). Also available as [GitHub Releases](https://github.com/Sparehash/sparehash-cli/releases/latest) binaries, a [Docker image](https://github.com/orgs/Sparehash/packages/container/package/sparehash-cli) and on [PyPI](https://pypi.org/project/sparehash-cli/).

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

A small Node launcher (`bin/sparehash-cli.js`) that starts the prebuilt binary from the matching platform package: `@sparehash/cli-linux-x64`, `-darwin-x64`, `-darwin-arm64` or `-win32-x64`. It runs on Linux and Windows with an x86-64 processor and on macOS 12 or later (Intel and Apple Silicon); ARM Linux and ARM Windows are not supported, because there is no mining engine for them. The binaries are the same files as [GitHub Release v__VERSION__](https://github.com/Sparehash/sparehash-cli/releases/tag/v__VERSION__). There are no install scripts, and the launcher makes no network calls.

## Links

- npm: <https://www.npmjs.com/package/@sparehash/cli>
- PyPI: <https://pypi.org/project/sparehash-cli/>
- Releases: <https://github.com/Sparehash/sparehash-cli/releases> · Changelog: [CHANGELOG.md](https://github.com/Sparehash/sparehash-cli/blob/main/CHANGELOG.md)
- Docker image: <https://github.com/orgs/Sparehash/packages/container/package/sparehash-cli>
- Desktop app: <https://github.com/Sparehash/sparehash-desktop>
- Docs: <https://sparehash.com/docs/headless>
- Website: <https://sparehash.com>
- Issues: <https://github.com/Sparehash/sparehash-cli/issues>
- Support: support@sparehash.com

## Licence notices

SpareHash is provided under the [Terms of Service](https://sparehash.com/terms) (see `LICENSE`). Licence texts for the third-party components it bundles, including the written offers of corresponding source code they require, ship in this package next to `LICENSE`.
