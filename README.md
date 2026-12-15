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

The npm and PyPI packages contain the same binaries as the GitHub release (v0.1.1) and have no install scripts; `packaging/` shows how they are built. The PyPI package is binary-only (platform wheels, no sdist).

### Download (v0.1.1)

| System | File | Size | SHA-256 |
| --- | --- | --- | --- |
| Linux x86-64 | [`sparehash-cli_0.1.1_linux_amd64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.1/sparehash-cli_0.1.1_linux_amd64.tar.gz) | 2.9 MB | `53af03c74715c1ba635fa7e656cda6f30065fe410e05cde71c7cd370994d31aa` |
| Linux ARM64 | [`sparehash-cli_0.1.1_linux_arm64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.1/sparehash-cli_0.1.1_linux_arm64.tar.gz) | 2.7 MB | `acb9e05eb9b3f64d2b663229251393bb48552385e1718928773ce57e63f0eed7` |
| macOS Intel | [`sparehash-cli_0.1.1_darwin_amd64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.1/sparehash-cli_0.1.1_darwin_amd64.tar.gz) | 2.9 MB | `fe381c0259d5faa3ec9893e119b08a3d2aa7aa0db7f1882f7a17d192f1592516` |
| macOS Apple Silicon | [`sparehash-cli_0.1.1_darwin_arm64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.1/sparehash-cli_0.1.1_darwin_arm64.tar.gz) | 2.7 MB | `0618d88c727c7f630f7a897618af3f971bb00ea1ed84ba45b75eb80737eda0a6` |
| Windows x86-64 | [`sparehash-cli_0.1.1_windows_amd64.zip`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.1/sparehash-cli_0.1.1_windows_amd64.zip) | 3.0 MB | `87506c3f88cab9756e4983b91e4cd2cf03149358d462163235dfaf2954ad3bc3` |
| Windows ARM64 | [`sparehash-cli_0.1.1_windows_arm64.zip`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.1/sparehash-cli_0.1.1_windows_arm64.zip) | 2.7 MB | `b0fc528a87db5beeffeb9eea3a931b6f6dd34e0a0444602e2bff2d92b502530a` |

Checksums are in [`SHA256SUMS`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.1/SHA256SUMS).

## Quick start

```sh
tar xzf sparehash-cli_0.1.1_linux_amd64.tar.gz
cd sparehash-cli-0.1.1-linux-amd64

./sparehash-cli pair --accept-terms SH-XXXX-XXXX   # code from Dashboard → Devices
./sparehash-cli run                                # mine in the foreground (Ctrl-C to stop)
./sparehash-cli status                             # JSON: account, status, hashrate, earnings
./sparehash-cli unpair
```

Running `sparehash-cli` with no arguments only prints the usage text. Nothing mines, and nothing connects to the network, until you pair with your own account (`pair --accept-terms`) and start `run`.

Options for `pair` and `run`: `--cpu 25|50|75` (default 50), `--always` or `--idle-only`, `--name`, `--data-dir`. Guide: <https://sparehash.com/docs/headless>.

## Docker

```sh
docker run -d --name sparehash --restart unless-stopped --cpus 2 \
  -e SPAREHASH_PAIR_CODE=SH-XXXX-XXXX -e SPAREHASH_ACCEPT_TERMS=yes \
  -v sparehash:/data ghcr.io/sparehash/sparehash-cli:latest
```

Multi-arch image (`linux/amd64`, `linux/arm64`): [`ghcr.io/sparehash/sparehash-cli`](https://github.com/orgs/Sparehash/packages/container/package/sparehash-cli).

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

SpareHash is provided under the [Terms of Service](https://sparehash.com/terms) (see [`LICENSE`](LICENSE)). It runs the open-source **XMRig** miner (GPL-3.0) as a separate process. The licence text and the written offer of corresponding source code are in [`XMRIG-GPL-3.0.txt`](XMRIG-GPL-3.0.txt); the source of the pinned release is at <https://github.com/xmrig/xmrig/releases/tag/v6.22.2>.
