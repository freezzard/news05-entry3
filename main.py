import os as zeta_os
import sys as zeta_sys


def zeta_pick_source():
    zeta_root = zeta_os.path.dirname(zeta_os.path.abspath(__file__))
    zeta_found = zeta_os.path.join(zeta_root, "entry.png")
    return zeta_found


def zeta_pick_target():
    zeta_wanted = zeta_os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    zeta_base = zeta_wanted
    zeta_missing = zeta_wanted == ""
    if zeta_missing:
        zeta_base = "/output"
    zeta_root = zeta_os.path.dirname(zeta_os.path.abspath(__file__))
    zeta_ok = zeta_os.path.isdir(zeta_base)
    zeta_dir = zeta_base
    zeta_fallback = zeta_ok is False
    if zeta_fallback:
        zeta_dir = zeta_root
    zeta_found = zeta_os.path.join(zeta_dir, "entry.png")
    return zeta_found


def zeta_move_bytes(zeta_from, zeta_to):
    zeta_in = open(zeta_from, "rb")
    zeta_blob = zeta_in.read()
    zeta_in.close()
    zeta_out = open(zeta_to, "wb")
    zeta_out.write(zeta_blob)
    zeta_out.close()
    zeta_count = len(zeta_blob)
    return zeta_count


zeta_from_path = zeta_pick_source()
zeta_to_path = zeta_pick_target()
zeta_total = zeta_move_bytes(zeta_from_path, zeta_to_path)
print("entry.png copied: %d bytes -> %s" % (zeta_total, zeta_to_path))
zeta_sys.exit(0)
