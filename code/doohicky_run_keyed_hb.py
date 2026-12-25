"""Run doohicky_run_hb.py against Wright's keyed onecard server (HB, 2026-12-24).

Mirrors jc_role_screen/auth_hb.load (Pharos's reads jeoozwwd, e5zwvqu7, 12-23): check the launcher's FULL sha256, exec
those same bytes as a module, select(PROFILE), check the port and context, read_key(). The key is put in THIS process's
environment under a throwaway name and the runner reads it from there (its --key-env); it is never printed, logged or
written. Every check is an explicit raise, never an assert.

    python -I -B -X utf8 doohicky_run_keyed_hb.py --launcher <path> --launcher-sha <64 hex> \
        --profile lab-gemma12b-small --n-ctx 16384 --base-url http://127.0.0.1:8007/v1 -- <doohicky_run_hb.py args>
"""
import argparse
import hashlib
import os
import runpy
import sys
import types
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
KEY_ENV = "HB_DOOHICKY_SERVER_KEY"


class Refused(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise Refused(msg)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--launcher", required=True)
    ap.add_argument("--launcher-sha", required=True)
    ap.add_argument("--profile", required=True)
    ap.add_argument("--n-ctx", type=int, required=True)
    ap.add_argument("--base-url", required=True)
    ap.add_argument("--runner", default="doohicky_run_hb.py", choices=["doohicky_run_hb.py", "doohicky_run_T_hb_20261225.py"],
                    help="which runner in this folder gets the key env (12-25: the arm T raw-prompt runner)")
    ap.add_argument("rest", nargs=argparse.REMAINDER, help="-- then doohicky_run_hb.py arguments (without --base-url/--key-env)")
    a = ap.parse_args()
    rest = [x for x in a.rest if x != "--"]
    need("--base-url" not in rest and "--key-env" not in rest, "give --base-url to this wrapper only; the key env is fixed")

    data = open(a.launcher, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    need(len(a.launcher_sha) == 64 and got == a.launcher_sha.lower(), "the launcher is not the approved one (full 64-hex sha256 required)")
    mod = types.ModuleType("onecard_serve_for_hb_doohicky")
    mod.__file__ = a.launcher
    exec(compile(data, a.launcher, "exec"), mod.__dict__)   # the hashed bytes, not a second read
    mod.select(a.profile)
    u = urlparse(a.base_url)
    need(u.scheme == "http" and u.hostname == "127.0.0.1" and u.port == int(mod.PORT), f"endpoint must be http://127.0.0.1:{mod.PORT}")
    need(a.n_ctx == int(mod.N_CTX), f"--n-ctx {a.n_ctx} is not the profile's context {mod.N_CTX}")
    key = mod.read_key()
    need(isinstance(key, str) and len(key) >= 16, "read_key returned no usable key")
    print(f"launcher ok sha {got[:16]} profile {a.profile} port {mod.PORT} n_ctx {mod.N_CTX} model_sha {str(getattr(mod, 'MODEL_SHA', ''))[:16]}")
    if rest == ["--list-models"]:   # print the ids the server answers to (ids only), then exit
        import requests
        r = requests.get(a.base_url.rstrip("/") + "/models", headers={"Authorization": f"Bearer {key}"}, timeout=20)
        del key
        print("models:", [m.get("id") for m in r.json().get("data", [])] if r.ok else f"HTTP {r.status_code}")
        return
    os.environ[KEY_ENV] = key
    del key
    sys.argv = [os.path.join(HERE, a.runner), "--base-url", a.base_url, "--key-env", KEY_ENV] + rest
    runpy.run_path(sys.argv[0], run_name="__main__")


if __name__ == "__main__":
    try:
        main()
    except Refused as e:
        print(f"REFUSED: {e}")
        sys.exit(2)
