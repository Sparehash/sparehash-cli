#!/usr/bin/env python3
"""Builds the npm and PyPI packages for sparehash-cli from the GitHub release assets.

    python3 build.py VERSION OUTDIR [RELEASE_DIR]

The binaries come from the published GitHub release, or before it is published from RELEASE_DIR (what
desktop/scripts/package-cli.sh wrote), and are verified against its SHA256SUMS, so the registry packages
hold exactly the bytes published on GitHub. Output:
    OUTDIR/npm/<package dirs>   (publish the platform packages first, then cli)
    OUTDIR/wheels/*.whl
"""
import base64, hashlib, io, json, os, shutil, sys, tarfile, urllib.request, zipfile

VERSION, OUT = sys.argv[1], os.path.abspath(sys.argv[2])
LOCAL = os.path.abspath(sys.argv[3]) if len(sys.argv) > 3 else None
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = f"https://github.com/Sparehash/sparehash-cli/releases/download/v{VERSION}"
DESC = ("Opt-in SpareHash miner for servers and headless machines: mines Monero with spare CPU and pays you. "
        "Nothing runs until you pair it with your own account.")
# Only systems the mining engine exists for (desktop/internal/engine/manifest.go PinnedReleases).
# (release os_arch, npm os, npm cpu, wheel platform tags)
TARGETS = [
    ("linux_amd64", "linux", "x64", ["manylinux2014_x86_64", "musllinux_1_1_x86_64"]),
    ("darwin_amd64", "darwin", "x64", ["macosx_12_0_x86_64"]),
    ("darwin_arm64", "darwin", "arm64", ["macosx_12_0_arm64"]),
    ("windows_amd64", "win32", "x64", ["win_amd64"]),
]

def fetch(name):
    if LOCAL:
        with open(os.path.join(LOCAL, name), "rb") as f:
            return f.read()
    with urllib.request.urlopen(f"{BASE}/{name}") as r:
        return r.read()

sums = {l.split()[1]: l.split()[0] for l in fetch("SHA256SUMS").decode().splitlines() if l.strip()}

def extract(os_arch):
    ext = "zip" if os_arch.startswith("windows") else "tar.gz"
    name = f"sparehash-cli_{VERSION}_{os_arch}.{ext}"
    data = fetch(name)
    if hashlib.sha256(data).hexdigest() != sums[name]:
        sys.exit(f"checksum mismatch for {name}")
    files = {}
    if ext == "zip":
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            for n in z.namelist():
                if not n.endswith("/"): files[os.path.basename(n)] = z.read(n)
    else:
        with tarfile.open(fileobj=io.BytesIO(data)) as t:
            for m in t.getmembers():
                if m.isfile(): files[os.path.basename(m.name)] = t.extractfile(m).read()
    return files

def write(path, data, mode=0o644):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f: f.write(data if isinstance(data, bytes) else data.encode())
    os.chmod(path, mode)

shutil.rmtree(OUT, ignore_errors=True)
readme_npm = open(f"{HERE}/README.npm.md").read().replace("__VERSION__", VERSION)
readme_pypi = open(f"{HERE}/README.pypi.md").read().replace("__VERSION__", VERSION)
launcher = open(f"{HERE}/npm-launcher.js").read()
common = {"license": "SEE LICENSE IN LICENSE", "homepage": "https://sparehash.com",
          "repository": {"type": "git", "url": "git+https://github.com/Sparehash/sparehash-cli.git"},
          "bugs": {"url": "https://github.com/Sparehash/sparehash-cli/issues", "email": "support@sparehash.com"},
          "author": "Kewlify LLC <support@sparehash.com>", "publishConfig": {"access": "public"}}
opt = {}

def wheel(wtags, exe, binary, lic, xmr, notices):
    pkg = "sparehash_cli"; dist = f"{pkg}-{VERSION}.dist-info"
    init = f'''"""SpareHash headless miner: starts the bundled prebuilt binary."""
from .__main__ import main

__all__ = ["main"]
__version__ = "{VERSION}"
'''
    main = '''import os
import platform
import subprocess
import sys

SUPPORTED = {("linux", "x86_64"), ("win32", "amd64"), ("darwin", "x86_64"), ("darwin", "arm64")}


def _binary():
    name = "sparehash-cli.exe" if sys.platform == "win32" else "sparehash-cli"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "bin", name)


def main():
    exe = _binary()
    if not os.path.isfile(exe):
        if (sys.platform, platform.machine().lower()) in SUPPORTED:
            sys.exit("sparehash-cli: the bundled binary is missing; reinstall the package")
        sys.exit("sparehash-cli: SpareHash cannot mine on this computer (%s, %s): there is no mining engine for it.\\n"
                 "It runs on Linux and Windows with an x86-64 processor and on macOS 12 or later." % (sys.platform, platform.machine()))
    try:
        os.chmod(exe, 0o755)
    except OSError:
        pass
    args = [exe] + sys.argv[1:]
    if sys.platform == "win32":
        sys.exit(subprocess.call(args))
    os.execv(exe, args)


if __name__ == "__main__":
    main()
'''
    classifiers = ["Development Status :: 4 - Beta", "Environment :: Console", "Intended Audience :: Developers",
                   "Intended Audience :: System Administrators", "License :: Other/Proprietary License",
                   "Operating System :: MacOS", "Operating System :: Microsoft :: Windows", "Operating System :: POSIX :: Linux",
                   "Programming Language :: Python :: 3"]
    urls = {"Homepage": "https://sparehash.com", "Documentation": "https://sparehash.com/docs/headless",
            "Repository": "https://github.com/Sparehash/sparehash-cli", "Issues": "https://github.com/Sparehash/sparehash-cli/issues",
            "Changelog": "https://github.com/Sparehash/sparehash-cli/blob/main/CHANGELOG.md",
            "Releases": "https://github.com/Sparehash/sparehash-cli/releases", "npm": "https://www.npmjs.com/package/@sparehash/cli",
            "Docker image": "https://github.com/orgs/Sparehash/packages/container/package/sparehash-cli"}
    meta = "Metadata-Version: 2.1\nName: sparehash-cli\nVersion: %s\nSummary: %s\nKeywords: sparehash,monero,xmr,mining,cli\n" % (VERSION, DESC)
    meta += "Author-email: Kewlify LLC <support@sparehash.com>\nLicense: Proprietary. See LICENSE (SpareHash Terms of Service) and XMRIG-GPL-3.0.txt.\n"
    meta += "".join(f"Classifier: {c}\n" for c in classifiers) + "".join(f"Project-URL: {k}, {v}\n" for k, v in urls.items())
    meta += "Requires-Python: >=3.8\nDescription-Content-Type: text/markdown\nLicense-File: LICENSE\nLicense-File: XMRIG-GPL-3.0.txt\nLicense-File: THIRD-PARTY-NOTICES.txt\n\n" + readme_pypi
    wheel = "Wheel-Version: 1.0\nGenerator: sparehash-cli packaging/build.py\nRoot-Is-Purelib: %s\n" % ("true" if binary is None else "false") + "".join(f"Tag: py3-none-{t}\n" for t in wtags)
    entries = {f"{pkg}/__init__.py": (init.encode(), 0o644), f"{pkg}/__main__.py": (main.encode(), 0o644),
               f"{dist}/METADATA": (meta.encode(), 0o644), f"{dist}/WHEEL": (wheel.encode(), 0o644),
               f"{dist}/entry_points.txt": (b"[console_scripts]\nsparehash-cli = sparehash_cli:main\n", 0o644),
               f"{dist}/top_level.txt": (b"sparehash_cli\n", 0o644),
               f"{dist}/licenses/LICENSE": (lic, 0o644), f"{dist}/licenses/XMRIG-GPL-3.0.txt": (xmr, 0o644),
               f"{dist}/licenses/THIRD-PARTY-NOTICES.txt": (notices, 0o644)}
    if binary is not None:
        entries[f"{pkg}/bin/{exe}"] = (binary, 0o755)
    record = "".join("%s,sha256=%s,%d\n" % (n, base64.urlsafe_b64encode(hashlib.sha256(b).digest()).rstrip(b"=").decode(), len(b)) for n, (b, _) in entries.items())
    record += f"{dist}/RECORD,,\n"
    entries[f"{dist}/RECORD"] = (record.encode(), 0o644)
    os.makedirs(f"{OUT}/wheels", exist_ok=True)
    wname = f"{pkg}-{VERSION}-py3-none-{'.'.join(wtags)}.whl"
    with zipfile.ZipFile(f"{OUT}/wheels/{wname}", "w", zipfile.ZIP_DEFLATED) as z:
        for n, (b, mode) in entries.items():
            zi = zipfile.ZipInfo(n, date_time=(2026, 12, 15, 0, 0, 0)); zi.external_attr = (0o100000 | mode) << 16; zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, b)
    print("built", wname)

# ---- npm platform packages + wheels
for os_arch, nos, ncpu, wtags in TARGETS:
    f = extract(os_arch)
    exe = "sparehash-cli.exe" if nos == "win32" else "sparehash-cli"
    binary, lic, xmr = f[exe], f["LICENSE"], f["XMRIG-GPL-3.0.txt"]
    notices = f.get("THIRD-PARTY-NOTICES.txt") or open(f"{HERE}/../../LICENSES/THIRD-PARTY-NOTICES.txt", "rb").read()
    name = f"@sparehash/cli-{nos}-{ncpu}"
    opt[name] = VERSION
    d = f"{OUT}/npm/cli-{nos}-{ncpu}"
    write(f"{d}/bin/{exe}", binary, 0o755)
    write(f"{d}/LICENSE", lic); write(f"{d}/XMRIG-GPL-3.0.txt", xmr); write(f"{d}/THIRD-PARTY-NOTICES.txt", notices)
    write(f"{d}/README.md", f"# {name}\n\n{DESC}\n\nThis is the prebuilt `sparehash-cli` binary for {nos}/{ncpu}. "
          "Install [`@sparehash/cli`](https://www.npmjs.com/package/@sparehash/cli) instead; it selects this package automatically. "
          "The binary is the same file as [GitHub Release v" + VERSION + "](https://github.com/Sparehash/sparehash-cli/releases/tag/v" + VERSION + ").\n")
    write(f"{d}/package.json", json.dumps({"name": name, "version": VERSION, "description": DESC, "os": [nos], "cpu": [ncpu],
          "files": ["bin", "LICENSE", "XMRIG-GPL-3.0.txt", "THIRD-PARTY-NOTICES.txt", "README.md"], "keywords": ["sparehash", "monero", "xmr", "mining", "cli"], **common}, indent=2) + "\n")

    wheel(wtags, exe, binary, lic, xmr, notices)

# pip on any other system would otherwise go back to 0.1.3, the last version with ARM wheels, which pairs
# there but can never mine. This wheel only says so.
wheel(["any"], "sparehash-cli", None, lic, xmr, notices)

# ---- npm main package
d = f"{OUT}/npm/cli"
write(f"{d}/bin/sparehash-cli.js", launcher, 0o755)
write(f"{d}/README.md", readme_npm); write(f"{d}/LICENSE", lic); write(f"{d}/XMRIG-GPL-3.0.txt", xmr)
write(f"{d}/package.json", json.dumps({"name": "@sparehash/cli", "version": VERSION, "description": DESC,
      "bin": {"sparehash-cli": "bin/sparehash-cli.js"}, "optionalDependencies": opt, "engines": {"node": ">=16"},
      "files": ["bin", "README.md", "LICENSE", "XMRIG-GPL-3.0.txt"],
      "keywords": ["sparehash", "monero", "xmr", "mining", "cli", "headless", "docker"], **common}, indent=2) + "\n")
print("built npm packages in", f"{OUT}/npm")
