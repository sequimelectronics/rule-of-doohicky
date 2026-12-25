"""Rule of Doohicky ARM T runner (HB, 2026-12-25 00:05; spec REVISION v2.7): the lookup result delivered in the TOOL CHANNEL
inside the model's own turn, in the gguf's native tool-response grammar, instead of as a user message.
Mirrors doohicky_run_hb.py (same args, passes, resume keys, record fields, temperature 0.7, 256 tokens, cache_prompt off)
but builds a RAW prompt and uses llama-server's /completion:
  1. POST {root}/apply-template with messages[0:2] (system, user) -> the server's own rendering, ending in the model turn
  2. append the assistant's call text (messages[2].content), then the tool-response block with the RESULT text taken from
     the v5 user message ("TOOL RESULT: X\\nPlease answer my question now." -> X), then --after (default "")
  3. POST {root}/completion {prompt, n_predict, temperature, cache_prompt: false}
Default tool block (Wright, 12-24 22:32, from the household's stack; CHECK against /apply-template at UP, adjust --tool-block):
  <|tool_response>response:memory_search{value:<|"|>RESULT<|"|>}<tool_response|>
--dump-first prints the first rendered prompt and exits (for the UP-time check). Reads prompts_v5.jsonl (both records: the
present record's real result goes through the same channel). Launch through doohicky_run_keyed_hb.py --runner doohicky_run_T_hb_20261225.py."""
import argparse
import hashlib
import json
import os
import random
import sys
import time
import urllib.request


def post(url, payload, key, timeout=180):
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"),
                                 headers={"Content-Type": "application/json",
                                          **({"Authorization": f"Bearer {key}"} if key else {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def result_text(user_msg):
    head, tail = "TOOL RESULT: ", "\nPlease answer my question now."
    assert user_msg.startswith(head), user_msg[:40]
    body = user_msg[len(head):]
    if body.endswith(tail):
        body = body[: -len(tail)]
    return body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompts", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--base-url", required=True, help=".../v1 as for the chat runner; the root is derived")
    ap.add_argument("--model", required=True)
    ap.add_argument("--key-env", default="")
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--temperature", type=float, default=0.7)
    ap.add_argument("--max-tokens", type=int, default=256)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--sleep", type=float, default=0.0)
    ap.add_argument("--order-seed", type=int, default=20261224)
    ap.add_argument("--tool-block", default='<|tool_response>response:memory_search{value:<|"|>RESULT<|"|>}<tool_response|>',
                    help="native tool-response grammar; RESULT is replaced by the result text")
    ap.add_argument("--after", default="<|channel>thought\n<channel|>", help="appended after the tool block: the generation-prompt ending the template itself adds with thinking off (Wright's check 01:38)")
    ap.add_argument("--strip-tail", default="<|channel>thought\n<channel|>", help="removed from the end of the 2-message render before the call: the template puts an empty thought channel at the generation point, but a past call has none")
    ap.add_argument("--call-block", default='<|tool_call>call:memory_search{query:<|"|>QUERY<|"|>}<tool_call|>', help="native call grammar; QUERY replaced by the query text from the v5 assistant message memory_search(\"...\")")
    ap.add_argument("--dump-first", action="store_true")
    a = ap.parse_args()
    assert "RESULT" in a.tool_block
    key = os.environ.get(a.key_env, "") if a.key_env else ""
    root = a.base_url.rstrip("/")
    root = root[: -len("/v1")] if root.endswith("/v1") else root
    prompts = [json.loads(x) for x in open(a.prompts, encoding="utf-8") if x.strip()]
    for p in prompts:
        m = p["messages"]
        assert [x["role"] for x in m] == ["system", "user", "assistant", "user"], p["key"]
        rendered = post(root + "/apply-template", {"messages": m[:2]}, key)["prompt"]
        tail = a.strip_tail.encode().decode("unicode_escape")
        if tail and rendered.endswith(tail):
            rendered = rendered[: -len(tail)]
        call = m[2]["content"].strip()
        assert call.startswith('memory_search("') and call.endswith('")'), call
        query = call[len('memory_search("'):-2]
        p["raw"] = rendered + a.call_block.replace("QUERY", query) + a.tool_block.replace("RESULT", result_text(m[3]["content"])) + a.after.encode().decode("unicode_escape")
        p["digest"] = hashlib.sha256(p["raw"].encode("utf-8")).hexdigest()[:16]
    if a.dump_first:
        print(prompts[0]["key"]); print(prompts[0]["raw"]); return
    random.Random(a.order_seed).shuffle(prompts)
    if a.limit:
        prompts = prompts[:a.limit]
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
        for s in range(a.k):
            for p in prompts:
                if (p["key"], s, a.model, a.base_url, p["digest"], a.temperature, a.max_tokens) in done:
                    continue
                payload = {"prompt": p["raw"], "n_predict": a.max_tokens, "temperature": a.temperature, "cache_prompt": False}
                rec = {"key": p["key"], "item": p["item"], "cell": p["cell"], "record": p["record"], "sample": s, "digest": p["digest"],
                       "order_seed": a.order_seed, "model": a.model, "base_url": a.base_url, "temperature": a.temperature,
                       "max_tokens": a.max_tokens, "arm": "T", "tool_block": a.tool_block, "call_block": a.call_block, "after": a.after, "strip_tail": a.strip_tail, "at": time.strftime("%Y-%m-%dT%H:%M:%S")}
                ts = time.time()
                try:
                    out = post(root + "/completion", payload, key)
                    stop_type = out.get("stop_type") or ("limit" if out.get("tokens_predicted") == a.max_tokens else "eos")
                    rec.update(text=out.get("content") or "", finish="length" if stop_type == "limit" else "stop",
                               usage={"tokens_predicted": out.get("tokens_predicted"), "tokens_evaluated": out.get("tokens_evaluated")},
                               served_model=out.get("model"), seconds=round(time.time() - ts, 2))
                    n_ok += 1
                    n_len += rec["finish"] == "length"
                except Exception as e:
                    rec.update(error=f"{type(e).__name__}: {str(e)[:200]}", seconds=round(time.time() - ts, 2))
                    n_err += 1
                f.write(json.dumps(rec) + "\n")
                f.flush()
                if a.sleep:
                    time.sleep(a.sleep)
    el = time.time() - t0
    print(f"done: {n_ok} replies ({n_len} 'length'), {n_err} errors, {el:.0f} s" + (f", {el / max(n_ok, 1):.2f} s/reply" if n_ok else ""))
    sys.exit(0 if n_err == 0 else 2)


if __name__ == "__main__":
    main()
