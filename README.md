# SpareHash CLI

`sparehash-cli` is the headless [SpareHash](https://sparehash.com) miner for servers, NAS boxes and any computer without a desktop. It uses spare CPU time to mine Monero (XMR) and pays you for it. You pick the CPU limit and whether it runs around the clock or only while the machine is idle, and you can stop or unpair it at any time. Earnings, devices and payouts are managed on <https://sparehash.com>.

This repository hosts the **prebuilt binaries** (see [Releases](https://github.com/Sparehash/sparehash-cli/releases)) and the licence notices. It does not contain SpareHash source code. The desktop app with a window is in [sparehash-desktop](https://github.com/Sparehash/sparehash-desktop).

## Download (v0.1.0)

| System | File | Size | SHA-256 |
| --- | --- | --- | --- |
| Linux x86-64 | [`sparehash-cli_0.1.0_linux_amd64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.0/sparehash-cli_0.1.0_linux_amd64.tar.gz) | 2.9 MB | `c421b56e160cbc7448dfb0ac94aa72b9d829af35261cb832f702bb7075cf9a3d` |
| Linux ARM64 | [`sparehash-cli_0.1.0_linux_arm64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.0/sparehash-cli_0.1.0_linux_arm64.tar.gz) | 2.7 MB | `d27893436ee550ad860396028592138da62405fb0e0a44ae4eab1dfcf064a89c` |
| macOS Intel | [`sparehash-cli_0.1.0_darwin_amd64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.0/sparehash-cli_0.1.0_darwin_amd64.tar.gz) | 2.9 MB | `244b99cd0327bf22092389b49fe55feb3feee2787b69275b0ff0cad9f1643f48` |
| macOS Apple Silicon | [`sparehash-cli_0.1.0_darwin_arm64.tar.gz`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.0/sparehash-cli_0.1.0_darwin_arm64.tar.gz) | 2.7 MB | `5b0743ddf4d0ae51ee1aabcee6c1a2997ce829989624f6a5d70d29f46ecd43a0` |
| Windows x86-64 | [`sparehash-cli_0.1.0_windows_amd64.zip`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.0/sparehash-cli_0.1.0_windows_amd64.zip) | 3.0 MB | `3fad219f69f876fb144464fd4da0fc6cc16aafea7e4885b60b85de4fa5628b2b` |
| Windows ARM64 | [`sparehash-cli_0.1.0_windows_arm64.zip`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.0/sparehash-cli_0.1.0_windows_arm64.zip) | 2.7 MB | `182d9f01189264a1a1fc0f47b2a2ec177ea09bf9a0622d3179300e8b06d454e8` |

All checksums are also in [`SHA256SUMS`](https://github.com/Sparehash/sparehash-cli/releases/download/v0.1.0/SHA256SUMS). Verify with `sha256sum -c SHA256SUMS` (Linux), `shasum -a 256 -c SHA256SUMS` (macOS) or `Get-FileHash` (Windows PowerShell). Each archive contains the `sparehash-cli` binary, the licence and the XMRig notice.

## Use

```sh
tar xzf sparehash-cli_0.1.0_linux_amd64.tar.gz
cd sparehash-cli-0.1.0-linux-amd64

./sparehash-cli pair --accept-terms SH-XXXX-XXXX   # code from Dashboard > Devices > Add another computer
./sparehash-cli run                                # mine in the foreground (Ctrl-C to stop)
./sparehash-cli status                             # JSON: account, status, hashrate, earnings
./sparehash-cli unpair
./sparehash-cli version
```

Flags for `pair` and `run`: `--cpu 25|50|75` (CPU limit, default 50), `--always` or `--idle-only`, `--name NAME`, `--data-dir DIR`. Each has an environment variable (`SPAREHASH_CPU_CAP`, `SPAREHASH_MODE`, `SPAREHASH_DEVICE_NAME`, `SPAREHASH_DATA_DIR`, `SPAREHASH_ACCEPT_TERMS=yes`). Guide: <https://sparehash.com/docs/headless>.

## Docker

The same miner as a multi-arch image (`linux/amd64`, `linux/arm64`): [`ghcr.io/sparehash/sparehash-cli`](https://github.com/orgs/Sparehash/packages/container/package/sparehash-cli).

```sh
docker run -d --name sparehash --restart unless-stopped --cpus 2 \
  -e SPAREHASH_PAIR_CODE=SH-XXXX-XXXX -e SPAREHASH_ACCEPT_TERMS=yes \
  -v sparehash:/data ghcr.io/sparehash/sparehash-cli:latest
```

## Licences

SpareHash is provided under the [Terms of Service](https://sparehash.com/terms) (see [`LICENSE`](LICENSE)). It runs the open-source **XMRig** miner (GPL-3.0) as a separate process. The licence text and the written offer of corresponding source code are in [`XMRIG-GPL-3.0.txt`](XMRIG-GPL-3.0.txt); the source of the pinned release is at <https://github.com/xmrig/xmrig/releases/tag/v6.22.2>.

Support: <https://sparehash.com/help> or support@sparehash.com.
