"""Chapter 15's command list, its man pages and pictures, made from Emkay Terminal itself.

    pip install "emkay-terminal[docs]"
    python tools/terminal.py

The command list between <!-- commands … --> and <!-- /commands --> in
docs/15-terminal.md comes from the same words as the terminal's `help` and
`man`, and every command's man page is written to docs/terminal/<command>.md
(the list links to them; on emkay.ai/manual they open as a popup). The
pictures are drawn by running the terminal on a made-up Emkay. Run
it again when the terminal changes, so the manual and the terminal agree.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAPTER = ROOT / "docs" / "15-terminal.md"
MAN = ROOT / "docs" / "terminal"
PICTURES = ROOT / "images" / "pictures"

#: picture -> the keys typed (\r is Enter, \x18 is Ctrl+X)
SHOTS = {
    "terminal-welcome.svg": [],
    "terminal-man.svg": ["clear\\r", "man ls\\r"],
    "terminal-say-to.svg": ["clear\\r", 'ovos-say-to "what time is it"\\r', "emkay status\\r"],
    "terminal-top.svg": ["top\\r"],
    "terminal-xray.svg": ["clear\\r", 'ovos-say-to "what time is it"\\r', "clear\\r", "xray\\r"],
    "terminal-nano.svg": ["cd /opt/emkay/skills/ovos-skill-hello-example.emkay-voice\\r", "nano __init__.py\\r"],
}


def run(*args):
    return subprocess.run([sys.executable, "-m", "emkay_terminal.docs", *args], check=True,
                          capture_output=True, text=True).stdout


def main():
    text = CHAPTER.read_text(encoding="utf-8")
    listing = run("commands", "--links", "terminal/")
    text, n = re.subn(r"(<!-- commands: [^>]*-->\n).*?(<!-- /commands -->)",
                      lambda m: m.group(1) + "\n" + listing + "\n" + m.group(2), text, flags=re.S)
    if n != 1:
        sys.exit("docs/15-terminal.md has no <!-- commands … --> … <!-- /commands --> block")
    CHAPTER.write_text(text, encoding="utf-8")
    print(run("man", str(MAN)).strip())
    for name, keys in SHOTS.items():
        run("shot", str(PICTURES / name), *keys)
    print(f"Updated the command list, the man pages and {len(SHOTS)} pictures")


if __name__ == "__main__":
    main()
