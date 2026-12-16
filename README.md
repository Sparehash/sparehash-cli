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

The npm and PyPI packages contain the same binaries as the GitHub release (v0.1.2) and have no install scripts; `packaging/` shows how they are built. The PyPI package is binary-only (platform wheels, no sdist).

### Download (v0.1.2)

| System | File | Size | SHA-256 |
| --- | --- | --- | --- |
| Linux x86-64 | [`sparehash-cli_0.1.2_linux_amd64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.2/sparehash-cli_0.1.2_linux_amd64.tar.gz) | 2.9 MB | `e7d1baa40e80cfd9401b56d21c214cfd0c5288d6b4386be576ff6f2e462021a1` |
| Linux ARM64 | [`sparehash-cli_0.1.2_linux_arm64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.2/sparehash-cli_0.1.2_linux_arm64.tar.gz) | 2.7 MB | `92d82d638a6063a1af734e473778879248dfbc9e29edfaa4dc7f446c7ffb57be` |
| macOS Intel | [`sparehash-cli_0.1.2_darwin_amd64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.2/sparehash-cli_0.1.2_darwin_amd64.tar.gz) | 2.9 MB | `247abe0c68580be789a9a4ae30e2b2fdced0d2388b718bac541e73b43a01a9c1` |
| macOS Apple Silicon | [`sparehash-cli_0.1.2_darwin_arm64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.2/sparehash-cli_0.1.2_darwin_arm64.tar.gz) | 2.7 MB | `205eeecd8ef5a9e540001b0376e497e8e1e9781e91d5a7ab5bc9cfc8539839dc` |
| Windows x86-64 | [`sparehash-cli_0.1.2_windows_amd64.zip`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.2/sparehash-cli_0.1.2_windows_amd64.zip) | 3.0 MB | `0aa370e7e731d52b5dc7d4fe84509a5dfefe5473ce51b5d71a05ac709b7a6862` |
| Windows ARM64 | [`sparehash-cli_0.1.2_windows_arm64.zip`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.2/sparehash-cli_0.1.2_windows_arm64.zip) | 2.7 MB | `3f654ed7a99792ba7835ada487b77d8322d61bc5a45866c72dfd593726b74962` |

Checksums are in [`SHA256SUMS`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.2/SHA256SUMS).

## Quick start

```sh
tar xzf sparehash-cli_0.1.2_linux_amd64.tar.gz
cd sparehash-cli-0.1.2-linux-amd64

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
