<p align="center">
  <a href="https://sparehash.com"><img src="https://raw.githubusercontent.com/Sparehash/sparehash-cli/main/.github/logo.png" alt="SpareHash" width="280"></a>
</p>

<p align="center"><strong>The SpareHash miner for servers, NAS boxes and headless machines.</strong></p>

<p align="center">
  <a href="https://github.com/Sparehash/sparehash-cli/releases/latest"><img src="https://img.shields.io/github/v/release/Sparehash/sparehash-cli" alt="Release"></a>
  <a href="https://github.com/orgs/Sparehash/packages/container/package/sparehash-cli"><img src="https://img.shields.io/badge/docker-ghcr.io%2Fsparehash%2Fsparehash--cli-blue" alt="Docker image"></a>
</p>

`sparehash-cli` is [SpareHash](https://sparehash.com) without a window: it uses spare CPU time to mine Monero (XMR) and pays you for it. You choose the CPU limit and whether it runs around the clock or only while the machine is idle, and you can stop or unpair it at any time. Earnings, devices and payouts are managed on <https://sparehash.com>. Looking for the desktop app? See [sparehash-desktop](https://github.com/Sparehash/sparehash-desktop).

## Download (v0.1.0)

| System | File | Size | SHA-256 |
| --- | --- | --- | --- |
| Linux x86-64 | [`sparehash-cli_0.1.0_linux_amd64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.0/sparehash-cli_0.1.0_linux_amd64.tar.gz) | 2.9 MB | `c421b56e160cbc7448dfb0ac94aa72b9d829af35261cb832f702bb7075cf9a3d` |
| Linux ARM64 | [`sparehash-cli_0.1.0_linux_arm64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.0/sparehash-cli_0.1.0_linux_arm64.tar.gz) | 2.7 MB | `d27893436ee550ad860396028592138da62405fb0e0a44ae4eab1dfcf064a89c` |
| macOS Intel | [`sparehash-cli_0.1.0_darwin_amd64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.0/sparehash-cli_0.1.0_darwin_amd64.tar.gz) | 2.9 MB | `244b99cd0327bf22092389b49fe55feb3feee2787b69275b0ff0cad9f1643f48` |
| macOS Apple Silicon | [`sparehash-cli_0.1.0_darwin_arm64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.0/sparehash-cli_0.1.0_darwin_arm64.tar.gz) | 2.7 MB | `5b0743ddf4d0ae51ee1aabcee6c1a2997ce829989624f6a5d70d29f46ecd43a0` |
| Windows x86-64 | [`sparehash-cli_0.1.0_windows_amd64.zip`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.0/sparehash-cli_0.1.0_windows_amd64.zip) | 3.0 MB | `3fad219f69f876fb144464fd4da0fc6cc16aafea7e4885b60b85de4fa5628b2b` |
| Windows ARM64 | [`sparehash-cli_0.1.0_windows_arm64.zip`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.0/sparehash-cli_0.1.0_windows_arm64.zip) | 2.7 MB | `182d9f01189264a1a1fc0f47b2a2ec177ea09bf9a0622d3179300e8b06d454e8` |

Checksums are in [`SHA256SUMS`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.0/SHA256SUMS).

## Quick start

```sh
tar xzf sparehash-cli_0.1.0_linux_amd64.tar.gz
cd sparehash-cli-0.1.0-linux-amd64

./sparehash-cli pair --accept-terms SH-XXXX-XXXX   # code from Dashboard → Devices
./sparehash-cli run                                # mine in the foreground (Ctrl-C to stop)
./sparehash-cli status                             # JSON: account, status, hashrate, earnings
./sparehash-cli unpair
```

Options for `pair` and `run`: `--cpu 25|50|75` (default 50), `--always` or `--idle-only`, `--name`, `--data-dir`. Guide: <https://sparehash.com/docs/headless>.

## Docker

```sh
docker run -d --name sparehash --restart unless-stopped --cpus 2 \
  -e SPAREHASH_PAIR_CODE=SH-XXXX-XXXX -e SPAREHASH_ACCEPT_TERMS=yes \
  -v sparehash:/data ghcr.io/sparehash/sparehash-cli:latest
```

Multi-arch image (`linux/amd64`, `linux/arm64`): [`ghcr.io/sparehash/sparehash-cli`](https://github.com/orgs/Sparehash/packages/container/package/sparehash-cli).

## Links

- Docs: <https://sparehash.com/docs>
- Website: <https://sparehash.com>
- Support: support@sparehash.com

## Licence notices

SpareHash is provided under the [Terms of Service](https://sparehash.com/terms) (see [`LICENSE`](LICENSE)). It runs the open-source **XMRig** miner (GPL-3.0) as a separate process. The licence text and the written offer of corresponding source code are in [`XMRIG-GPL-3.0.txt`](XMRIG-GPL-3.0.txt); the source of the pinned release is at <https://github.com/xmrig/xmrig/releases/tag/v6.22.2>.
