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

The npm and PyPI packages contain the same binaries as the GitHub release (v0.1.3) and have no install scripts; `packaging/` shows how they are built. The PyPI package is binary-only (platform wheels, no sdist).

### Download (v0.1.3)

| System | File | Size | SHA-256 |
| --- | --- | --- | --- |
| Linux x86-64 | [`sparehash-cli_0.1.3_linux_amd64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.3/sparehash-cli_0.1.3_linux_amd64.tar.gz) | 2.7 MB | `1ee17d5108eaf15924c530edf7fd13cdf97db560510c2dc8c32360397ed84175` |
| Linux ARM64 | [`sparehash-cli_0.1.3_linux_arm64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.3/sparehash-cli_0.1.3_linux_arm64.tar.gz) | 2.5 MB | `ea7a666be120ef82350af21fcbad6d00a5093c2ec13e21f5848a545a1a78a9a2` |
| macOS Intel | [`sparehash-cli_0.1.3_darwin_amd64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.3/sparehash-cli_0.1.3_darwin_amd64.tar.gz) | 2.8 MB | `09083ce83f1570228b3ad8f0fd42caf8967852f524393019447ef6c334ee495c` |
| macOS Apple Silicon | [`sparehash-cli_0.1.3_darwin_arm64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.3/sparehash-cli_0.1.3_darwin_arm64.tar.gz) | 2.6 MB | `aa6fe4265282bc924b008cef8f29154b7ba0d456e7b8ad35f8ccf4038bfcb356` |
| Windows x86-64 | [`sparehash-cli_0.1.3_windows_amd64.zip`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.3/sparehash-cli_0.1.3_windows_amd64.zip) | 2.8 MB | `945b82a1d723932e8886b3f3f3d6b2d36004747e381c73c8a597a4417de0e400` |
| Windows ARM64 | [`sparehash-cli_0.1.3_windows_arm64.zip`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.3/sparehash-cli_0.1.3_windows_arm64.zip) | 2.5 MB | `5d270d7458309300cec80de4376c2f130171b4a96fcf406d5b32bd9061e4ad0d` |

Checksums are in [`SHA256SUMS`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.3/SHA256SUMS).

## Quick start

```sh
tar xzf sparehash-cli_0.1.3_linux_amd64.tar.gz
cd sparehash-cli-0.1.3-linux-amd64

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

SpareHash is provided under the [Terms of Service](https://sparehash.com/terms) (see [`LICENSE`](LICENSE)). Licence texts for the third-party components it bundles, including the written offers of corresponding source code they require, are in [`XMRIG-GPL-3.0.txt`](XMRIG-GPL-3.0.txt) next to `LICENSE`.
