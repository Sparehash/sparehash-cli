# Changelog

Releases: <https://github.com/Sparehash/sparehash-cli/releases>.

## 0.1.4 - 2026-12-23

- ARM Linux and ARM Windows are no longer offered (GitHub, npm, PyPI, container image): there is no mining engine for them, so those builds could be paired but never mined. On such a computer the npm and PyPI packages now say so, and `pair` refuses before it uses up your code. Apple Silicon Macs stay supported.
- macOS 12 or later is needed (was 11).
- `unpair` also works next to a running miner, for example with `docker exec`.
- The miner only ever uses the settings SpareHash writes for it. Before, if that file was missing at the start, it could pick up the settings of an XMRig you run on your own and mine for that pool.
- If security software removes or blocks the mining engine, SpareHash stops and tells you. It is downloaded again only if you ask for it (`sparehash-cli retry-engine`). Before, it was downloaded again at the next start.
- A failed engine download is tried again instead of stopping for good.
- Every package carries the licence notices of the libraries it contains.
- Built with Go 1.26.12.

## 0.1.3 - 2026-12-21

The pool address now follows the server: every heartbeat answer carries the pool address (and whether it uses TLS), and the CLI saves a change and restarts its miner on it, so the pool can move without re-pairing. A TLS pool address is supported. An answer without the fields (an older server) changes nothing. The npm and PyPI packages and the Docker image are at 0.1.3 too.

## 0.1.2 - 2026-12-16

Rebuilt from the latest source for all six platforms; the npm and PyPI packages and the Docker image are at 0.1.2 too.

- Windows now reports its real version to the dashboard.
- Unpairing removes the device from your account even if the saved settings can't be read.
- A device renamed on the dashboard keeps its new name, and a pause keeps its reason.
- Simpler README and package pages.

## 0.1.1 - 2026-12-15

Also published on npm (`@sparehash/cli`) and PyPI (`sparehash-cli`), built from these release binaries.

Rebuilt with a clean build path; no private source paths are embedded in the binaries. Docker image `ghcr.io/sparehash/sparehash-cli` updated to 0.1.1.

## 0.1.0 - 2026-12-15

Superseded by 0.1.1. The 0.1.0 release and image were withdrawn.
