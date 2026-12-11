#!/usr/bin/env python3
"""Human: Fall Flat (macOS, Steam) controller + local split-screen fix.

Usage:
  python3 hff_fix.py            apply the fix
  python3 hff_fix.py --restore  put the original game file back
  python3 hff_fix.py [--restore] /path/to/Assembly-CSharp.dll   (non-default Steam library)
"""
import os, shutil, sys

DEFAULT = os.path.expanduser(
    "~/Library/Application Support/Steam/steamapps/common/Human Fall Flat/"
    "Human.app/Contents/Resources/Data/Managed/Assembly-CSharp.dll")

# (what it does, original bytes, patched bytes). Each original must occur exactly once.
PATCHES = [
    ("Recognize Steam's virtual pad by its current name 'Microsoft GamePad-1'",
     "394d006900630072006f0073006f00660074002000530074007200650061006d0069006e006700470061006d0065005000610064002d00310000",
     "274d006900630072006f0073006f00660074002000470061006d0065005000610064002d003100000061006d0065005000610064002d00310000"),
    ("Ignore the raw 8BitDo device so the controller is not counted twice",
     "0d770065006200630061006d0000",
     "0d380062006900740064006f0000"),
    ("Player 2 joins with Y/Triangle (Start never reaches the game) and the duplicate-device gate is off",
     "00ddcc00000011066fa50300066ff402000639bb00000011066fa50300066ff302000639aa00000009173e1200000011",
     "00ddcc00000011066f980300066ff402000639bb00000011066f980300066ff302000639aa000000091e3e1200000011"),
    ("Holding Y/Triangle (not Start) completes the join",
     "00027b581000046fa50300066ff4020006394c00",
     "00027b581000046f980300066ff4020006394c00"),
]


def apply(path, backup):
    data = open(path, "rb").read()
    out = data
    for desc, old, new in PATCHES:
        old, new = bytes.fromhex(old), bytes.fromhex(new)
        if out.count(new) == 1 and old not in out:
            print("already done:", desc)
            continue
        if out.count(old) != 1:
            sys.exit("Stopped, nothing changed: this game version looks different (%s).\n"
                     "If you used Steam's 'Verify integrity', run the script again." % desc)
        out = out.replace(old, new)
        print("ok:", desc)
    if out == data:
        return
    if not os.path.exists(backup):
        shutil.copy2(path, backup)
        print("backup:", backup)
    open(path, "wb").write(out)
    print("\nDone. Now set the Steam controller layout to 'Gamepad' (see README).")


def restore(path, backup):
    if not os.path.exists(backup):
        sys.exit("No backup found at %s. Use Steam > Human: Fall Flat > Properties > "
                 "Installed Files > Verify integrity instead." % backup)
    shutil.copy2(backup, path)
    print("Original game file restored.")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--restore"]
    path = args[0] if args else DEFAULT
    if not os.path.isfile(path):
        sys.exit("Game file not found: %s\nPass the path to Assembly-CSharp.dll as an argument." % path)
    (restore if "--restore" in sys.argv else apply)(path, path + ".orig")
