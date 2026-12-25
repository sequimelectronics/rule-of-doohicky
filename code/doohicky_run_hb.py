"""Rule of Doohicky test: runner (HB, 2026-12-24; spec REVISION v2.1). Sends every prompt in PROMPTS.jsonl k times to an
OpenAI-compatible chat endpoint and appends one JSON line per reply (key, sample, model, finish, text, usage, time).
Resumes: keys+samples already in OUT are skipped. Fresh reads: a unique nonce-free request each time, cache_prompt off
where the server supports it (llama-server). No key is ever printed; it is read from the env var named by --key-env.

    python -I -B doohicky_run_hb.py --prompts prompts_v1.jsonl --out OUT.jsonl --base-url URL --model ID
        [--key-env NAME] [--k 5] [--temperature 0.7] [--max-tokens 256] [--limit N] [--sleep S]
"""
import argparse
import hashlib
import random
import json
import os
import sys
import time
import urllib.request


def post(url, payload, key, timeout=180):
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"),
                                 headers={"Content-Type": "application/json",
                                          **({"Authorization": f"Bearer {key}"} if key else {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompts", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--base-url", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--key-env", default="")
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--temperature", type=float, default=0.7)
    ap.add_argument("--max-tokens", type=int, default=256)
    ap.add_argument("--limit", type=int, default=0, help="only the first N prompts (timing)")
    ap.add_argument("--sleep", type=float, default=0.0)
    ap.add_argument("--order-seed", type=int, default=20261224, help="shuffle prompt order (balance cells over time)")
    a = ap.parse_args()
    key = os.environ.get(a.key_env, "") if a.key_env else ""
    url = a.base_url.rstrip("/") + "/chat/completions"
    prompts = [json.loads(x) for x in open(a.prompts, encoding="utf-8") if x.strip()]
    for p in prompts:
        p["digest"] = hashlib.sha256(json.dumps(p["messages"], sort_keys=True).encode("utf-8")).hexdigest()[:16]
    random.Random(a.order_seed).shuffle(prompts)   # Astra: balance prompt order; seed recorded
    if a.limit:
        prompts = prompts[:a.limit]
    def rkey(key, s, digest):   # resume key pinned to model, prompt digest and settings (Astra)
        return (key, s, a.model, a.base_url, digest, a.temperature, a.max_tokens)
    done = set()
    if os.path.exists(a.out):
        for x in open(a.out, encoding="utf-8"):
            if x.strip():
                r = json.loads(x)
                if not r.get("error"):
                    done.add((r["key"], r["sample"], r["model"], r["base_url"], r.get("digest"), r["temperature"], r["max_tokens"]))
    n_ok = n_err = n_len = 0
    t0 = time.time()
    with open(a.out, "a", encoding="utf-8", newline="\n") as f:
        for s in range(a.k):          # PASSES (Astra 12-24): sample s for ALL prompts before sample s+1, so a run cut
            for p in prompts:         # short leaves whole balanced passes; the analysis uses only COMPLETE passes
                if rkey(p["key"], s, p["digest"]) in done:
                    continue
                payload = {"model": a.model, "messages": p["messages"], "temperature": a.temperature,
                           "max_tokens": a.max_tokens, "cache_prompt": False}
                rec = {"key": p["key"], "item": p["item"], "cell": p["cell"], "record": p["record"], "sample": s, "digest": p["digest"], "order_seed": a.order_seed,
                       "model": a.model, "base_url": a.base_url, "temperature": a.temperature,
                       "max_tokens": a.max_tokens, "at": time.strftime("%Y-%m-%dT%H:%M:%S")}
                ts = time.time()
                try:
                    out = post(url, payload, key)
                    ch = out["choices"][0]
                    rec.update(text=ch["message"].get("content") or "", finish=ch.get("finish_reason"),
                               usage=out.get("usage"), served_model=out.get("model"), seconds=round(time.time() - ts, 2))
                    n_ok += 1
                    n_len += rec["finish"] == "length"
                except Exception as e:  # recorded, retried on resume
                    rec.update(error=f"{type(e).__name__}: {str(e)[:200]}", seconds=round(time.time() - ts, 2))
                    n_err += 1
                f.write(json.dumps(rec) + "\n")
                f.flush()
                if a.sleep:
                    time.sleep(a.sleep)
    el = time.time() - t0
    print(f"done: {n_ok} replies ({n_len} 'length'), {n_err} errors, {el:.0f} s"
          + (f", {el / max(n_ok, 1):.2f} s/reply" if n_ok else ""))
    sys.exit(0 if n_err == 0 else 2)


if __name__ == "__main__":
    main()
