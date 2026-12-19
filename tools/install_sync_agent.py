#!/usr/bin/env python3
"""Keep the custodian's Mac checkout current without a session (GIT-LOCAL-SYNC-01 point 11).

Installs a macOS launchd agent that runs ``tools/sync_local.py`` for this checkout every 15 minutes
and at login. ``sync_local`` only fast-forwards and never touches local work, so running it in the
background is safe: when the checkout has uncommitted or unpushed work it says so in the log and
changes nothing.

    python3 tools/install_sync_agent.py              # install (or reinstall) and start it
    python3 tools/install_sync_agent.py --status     # is it loaded, and the last lines of its log
    python3 tools/install_sync_agent.py --uninstall  # stop it and remove it
    python3 tools/install_sync_agent.py --print      # show the agent file, change nothing

Run it in your own Terminal (``make install-sync-agent``), not from a session's shell: the agent must
be registered with your login session. The log is ``~/Library/Logs/sentient-constitution-sync.log``.
If the log shows "Operation not permitted", macOS is blocking background access to the Documents
folder: give the ``Python.app`` that the agent file names Full Disk Access (System Settings > Privacy &
Security; ``--print`` shows the path, and ``open -R <path up to Python.app>`` selects it in Finder), or
move the checkout out of Documents. The agent starts ``Python.app`` itself, not the ``python3`` wrapper,
because macOS applies that permission to the app bundle.
"""

from __future__ import annotations

import argparse
import os
import plistlib
import subprocess
import sys
from pathlib import Path

LABEL = "org.sentientconstitution.sync-local"
INTERVAL_SECONDS = 15 * 60


def agent_path(home: Path) -> Path:
    return home / "Library" / "LaunchAgents" / f"{LABEL}.plist"


def log_path(home: Path) -> Path:
    return home / "Library" / "Logs" / "sentient-constitution-sync.log"


def build_plist(root: Path, python: str, home: Path, interval: int = INTERVAL_SECONDS) -> dict:
    log = str(log_path(home))
    return {
        "Label": LABEL,
        "ProgramArguments": [python, str(root / "tools" / "sync_local.py"), "--root", str(root)],
        "WorkingDirectory": str(root),
        "StartInterval": interval,
        "RunAtLoad": True,
        "ProcessType": "Background",
        "LowPriorityIO": True,
        "StandardOutPath": log,
        "StandardErrorPath": log,
        # launchd starts with a bare PATH; git must be found
        "EnvironmentVariables": {"PATH": "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"},
    }


def agent_python(base_prefix: str | None = None, executable: str | None = None,
                 platform: str | None = None) -> str:
    """The Python the agent runs: on macOS the framework's ``Python.app`` when it exists.

    macOS grants Full Disk Access to an app bundle. A framework Python started through its ``bin``
    wrapper (``/usr/bin/python3``, ``.../Versions/3.9/bin/python3.9``) is not covered by a grant to
    ``Python.app``, so the agent starts the bundle's own executable, which is.
    """
    base_prefix = sys.base_prefix if base_prefix is None else base_prefix
    executable = sys.executable if executable is None else executable
    platform = sys.platform if platform is None else platform
    if platform == "darwin":
        app = Path(base_prefix) / "Resources" / "Python.app" / "Contents" / "MacOS" / "Python"
        if app.is_file():
            return str(app)
    return executable


def unwritable_folder(folder: Path) -> str | None:
    """Say how to fix ``folder`` when it exists but this account cannot write to it, else None.

    ``~/Library/LaunchAgents`` is sometimes created by an installer run with admin rights and left
    owned by root; the agent file then cannot be saved and the install fails with "Permission denied".
    """
    if not folder.exists() or os.access(folder, os.W_OK):
        return None
    try:
        import pwd
        owner = pwd.getpwuid(folder.stat().st_uid).pw_name
    except (ImportError, KeyError):
        owner = str(folder.stat().st_uid)
    user = os.environ.get("USER") or "$(whoami)"
    return (f"install-sync-agent: {folder} is owned by {owner} and this account cannot write to it.\n"
            f"Give it back to your account in Terminal (asks for your password), then rerun make install-sync-agent:\n"
            f"    sudo chown {user}:staff {folder}")


def launchctl(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["launchctl", *args], capture_output=True, text=True)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".")
    ap.add_argument("--interval", type=int, default=INTERVAL_SECONDS, help="seconds between runs (default %(default)s)")
    group = ap.add_mutually_exclusive_group()
    group.add_argument("--uninstall", action="store_true")
    group.add_argument("--status", action="store_true")
    group.add_argument("--print", dest="print_only", action="store_true")
    args = ap.parse_args(argv)

    root = Path(args.root).resolve()
    home = Path.home()
    plist = build_plist(root, agent_python(), home, args.interval)
    target = agent_path(home)
    domain = f"gui/{os.getuid()}"

    if args.print_only:
        sys.stdout.write(plistlib.dumps(plist).decode())
        return 0
    if sys.platform != "darwin":
        print("install-sync-agent: this sets up a macOS launchd agent; run it on the Mac that holds the checkout")
        return 1
    if args.status:
        loaded = launchctl("print", f"{domain}/{LABEL}").returncode == 0
        print(f"{LABEL}: {'loaded' if loaded else 'not loaded'} ({target}{'' if target.exists() else ', file missing'})")
        log = log_path(home)
        if log.exists():
            print(f"last lines of {log}:")
            print("\n".join(log.read_text(errors="replace").splitlines()[-8:]))
        return 0
    if args.uninstall:
        launchctl("bootout", f"{domain}/{LABEL}")
        if target.exists():
            target.unlink()
        print(f"removed {LABEL}")
        return 0

    if not (root / "tools" / "sync_local.py").is_file():
        print(f"install-sync-agent: {root} is not the repository root (no tools/sync_local.py)")
        return 1
    problem = unwritable_folder(target.parent) or unwritable_folder(log_path(home).parent)
    if problem:
        print(problem)
        return 1
    target.parent.mkdir(parents=True, exist_ok=True)
    log_path(home).parent.mkdir(parents=True, exist_ok=True)
    launchctl("bootout", f"{domain}/{LABEL}")  # reinstall cleanly; fails harmlessly when not loaded
    target.write_bytes(plistlib.dumps(plist))
    proc = launchctl("bootstrap", domain, str(target))
    if proc.returncode:
        print(f"install-sync-agent: launchctl bootstrap failed: {(proc.stderr or proc.stdout).strip()}")
        return 1
    print(f"installed {LABEL}: runs sync-local for {root} every {args.interval // 60} min and at login")
    print(f"log: {log_path(home)}  (check with: make sync-agent-status)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
