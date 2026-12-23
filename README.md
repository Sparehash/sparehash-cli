<p align="center">
  <a href="https://sparehash.com"><img src="https://raw.githubusercontent.com/Sparehash/sparehash-cli/main/.github/logo.png" alt="SpareHash" width="280"></a>
</p>

<p align="center"><strong>The SpareHash miner for servers, NAS boxes and headless machines.</strong></p>

<p align="center">
  <a href="https://www.npmjs.com/package/@sparehash/cli"><img src="https://img.shields.io/npm/v/@sparehash/cli.svg" alt="npm"></a>
  <a href="https://pypi.org/project/sparehash-cli/"><img src="https://img.shields.io/pypi/v/sparehash-cli.svg" alt="PyPI"></a>
  <a href="https://github.com/Sparehash/sparehash-cli/releases/latest"><img src="https://img.shields.io/github/v/release/Sparehash/sparehash-cli" alt="Release"></a>
  <a href="https://github.com/orgs/Sparehash/packages/container/package/sparehash-cli"><img src="https://img.shields.io/badge/docker-ghcr.io%2Fsparehash%2Fsparehash--cli-blue" alt="Docker image"></a>
</p>

`sparehash-cli` is [SpareHash](https://sparehash.com) without a window: it uses spare CPU time to mine Monero (XMR) and pays you for it. You choose the CPU limit and whether it runs around the clock or only while the machine is idle, and you can stop or unpair it at any time. Earnings, devices and payouts are managed on <https://sparehash.com>. Looking for the desktop app? See [sparehash-desktop](https://github.com/Sparehash/sparehash-desktop).

## Install

| Method | Command |
|---|---|
| npm | `npm i -g @sparehash/cli` or `npx @sparehash/cli` ([npm](https://www.npmjs.com/package/@sparehash/cli)) |
| pip | `pipx install sparehash-cli` or `pip install sparehash-cli` ([PyPI](https://pypi.org/project/sparehash-cli/)) |
| GitHub Releases | prebuilt binaries for Linux, macOS and Windows, below ([latest](https://github.com/Sparehash/sparehash-cli/releases/latest)) |
| Docker | `docker pull ghcr.io/sparehash/sparehash-cli:latest`, see [Docker](#docker) |
| Desktop app | prefer a window? [SpareHash for Windows, macOS and Linux](https://github.com/Sparehash/sparehash-desktop/releases/latest) |

The npm and PyPI packages contain the same binaries as the GitHub release (v0.1.4) and have no install scripts; `packaging/` shows how they are built. The PyPI package is binary-only (platform wheels, no sdist).

### Download (v0.1.4)

| System | File | Size | SHA-256 |
| --- | --- | --- | --- |
| Linux x86-64 | [`sparehash-cli_0.1.4_linux_amd64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.4/sparehash-cli_0.1.4_linux_amd64.tar.gz) | 3.0 MB | `2d614c3bb73f40484eb580fbe713c1c5a809dceaa3650b2f666ff6a8847d896d` |
| macOS Intel | [`sparehash-cli_0.1.4_darwin_amd64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.4/sparehash-cli_0.1.4_darwin_amd64.tar.gz) | 2.9 MB | `72f1a976f19d0e1594d0aa21ea5c708959ef5e6208bedf7954c489e34f897edd` |
| macOS Apple Silicon | [`sparehash-cli_0.1.4_darwin_arm64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.4/sparehash-cli_0.1.4_darwin_arm64.tar.gz) | 2.7 MB | `f0a312f972dbf2f30da45c6eeb011239b76d3244ede7c2b3e2875d1778488125` |
| Windows x86-64 | [`sparehash-cli_0.1.4_windows_amd64.zip`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.4/sparehash-cli_0.1.4_windows_amd64.zip) | 3.0 MB | `52a0cb9ce9da71e175c7ea746b867ed21cbadc9a259fe6e25ec70953dcba293e` |

macOS 12 or later, Linux and Windows with an x86-64 processor. ARM Linux and ARM Windows are not supported: there is no mining engine for them, so versions before 0.1.4 could be paired there but never mined.

Checksums are in [`SHA256SUMS`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.4/SHA256SUMS).

## Quick start

```sh
tar xzf sparehash-cli_0.1.4_linux_amd64.tar.gz
cd sparehash-cli-0.1.4-linux-amd64

./sparehash-cli pair --accept-terms SH-XXXX-XXXX   # code from Dashboard → Devices
./sparehash-cli run                                # mine in the foreground (Ctrl-C to stop)
./sparehash-cli status                             # JSON: account, status, hashrate, earnings
./sparehash-cli unpair
```

Running `sparehash-cli` with no arguments only prints the usage text. Nothing mines, and nothing connects to the network, until you pair with your own account (`pair --accept-terms`) and start `run`.

Options for `pair` and `run`: `--cpu 25|50|75` (default 25; the Docker image sets 50), `--always` or `--idle-only`, `--name`, `--data-dir`. Guide: <https://sparehash.com/docs/headless>.

## Docker

```sh
docker run -d --name sparehash --restart unless-stopped --cpus 2 \
  -e SPAREHASH_PAIR_CODE=SH-XXXX-XXXX -e SPAREHASH_ACCEPT_TERMS=yes \
  -v sparehash:/data ghcr.io/sparehash/sparehash-cli:latest
```

Image for `linux/amd64`: [`ghcr.io/sparehash/sparehash-cli`](https://github.com/orgs/Sparehash/packages/container/package/sparehash-cli).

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

SpareHash is provided under the [Terms of Service](https://sparehash.com/terms) (see [`LICENSE`](LICENSE)). Licence texts for the third-party components it bundles, including the written offers of corresponding source code they require, are in [`XMRIG-GPL-3.0.txt`](XMRIG-GPL-3.0.txt) next to `LICENSE`.
