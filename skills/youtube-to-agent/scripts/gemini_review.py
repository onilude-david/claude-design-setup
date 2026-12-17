#!/usr/bin/env python3
"""Gemini's read of a public YouTube video, as a six-section build spec. The second opinion for youtube-to-agent.

    python gemini_review.py "<youtube url>" --start 12:30 --end 18:00 --samples 2 \
        --focus "the deploy step" > notes/gemini-pass.md

Google fetches the video itself from the URL (nothing is downloaded here), at 1 frame per second by default, with
its own audio. Each sample is a separate request, because the same video and prompt give a different spec each time:
a claim in every sample is worth more than a claim in one.

The key comes from GEMINI_API_KEY in the environment, else ~/.config/watch/.env (the file /watch uses). It travels
in the x-goog-api-key header, never in a URL, and is never printed. Standard library only.
Exit codes: 0 ok, 2 bad arguments or video rejected, 3 no key or key refused, 4 every model failed.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API = "https://generativelanguage.googleapis.com/v1beta"
SECTIONS = Path(__file__).resolve().parent.parent / "references" / "spec-sections.md"
ENV_FILE = Path.home() / ".config" / "watch" / ".env"
# Used only when the model list can't be read. Names move; the live list is preferred.
FALLBACK_MODELS = ["gemini-3.7-flash", "gemini-flash-latest", "gemini-2.5-flash", "gemini-flash-lite-latest"]
YOUTUBE = re.compile(r"^https?://(?:(?:www\.|m\.)?youtube\.com/(?:watch\?\S*\bv=|shorts/|live/)|youtu\.be/)\S+$", re.I)


class Refused(Exception):
    """The request failed in a way a different model might not (quota, missing model, server error)."""


def die(code: int, message: str):
    print(f"[gemini_review] {message}", file=sys.stderr)
    raise SystemExit(code)


def seconds(value: str | None) -> int | None:
    if value is None:
        return None
    parts = value.strip().split(":")
    if not 1 <= len(parts) <= 3 or not all(p.isdigit() for p in parts):
        die(2, f"bad time '{value}': use SS, MM:SS or HH:MM:SS")
    total = 0
    for p in parts:
        total = total * 60 + int(p)
    return total


def clock(s: int) -> str:
    h, rest = divmod(s, 3600)
    m, sec = divmod(rest, 60)
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m:02d}:{sec:02d}"


def load_key() -> str:
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not key and ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "GEMINI_API_KEY":
                key = value.strip().strip('"').strip("'")
    if not key:
        die(3, f"no Gemini key. Get a free one at https://aistudio.google.com/apikey and put it after "
               f"GEMINI_API_KEY= in {ENV_FILE}")
    return key


def call(method: str, url: str, key: str, body: dict | None = None, timeout: float = 60.0) -> dict:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = Request(url, data=data, method=method,
                  headers={"x-goog-api-key": key, "Content-Type": "application/json"})
    try:
        with urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read())
    except HTTPError as exc:
        text = exc.read().decode("utf-8", errors="replace")
        try:
            message = json.loads(text)["error"]["message"]
        except (ValueError, KeyError, TypeError):
            message = text[:300]
        message = message.replace(key, "[redacted]")
        if exc.code in (401, 403) or "api key" in message.lower():
            die(3, f"Google refused the key (HTTP {exc.code}): {message}")
        if exc.code in (404, 429) or exc.code >= 500 or re.search(r"not (found|supported)|unsupported", message, re.I):
            raise Refused(f"HTTP {exc.code}: {message}") from None
        die(2, f"Gemini rejected the request (HTTP {exc.code}): {message}. Public videos only; private and "
               "unlisted ones are refused.")
    except (URLError, TimeoutError, OSError) as exc:
        raise Refused(f"network: {getattr(exc, 'reason', exc)}") from None


def model_chain(key: str, wanted: str | None) -> list[str]:
    """Up to four current flash models that can generate content, newest first."""
    if wanted:
        return [wanted]
    try:
        listing = call("GET", f"{API}/models?pageSize=1000", key)
    except Refused:
        return FALLBACK_MODELS
    names = []
    for m in listing.get("models", []):
        name = m.get("name", "").removeprefix("models/")
        if ("flash" in name and "generateContent" in m.get("supportedGenerationMethods", [])
                and not re.search(r"image|tts|audio|live|embed|exp|preview|thinking", name)):
            names.append(name)

    def rank(name: str):
        # Full flash before lite, then the highest version; "-latest" aliases (no number) go after numbered ones.
        version = ([int(x) for x in re.findall(r"\d+", name.split("-flash")[0])] + [0, 0, 0])[:3]
        return ("lite" in name, [-v for v in version], name)

    names.sort(key=rank)
    return names[:4] or FALLBACK_MODELS


def prompt(focus: str | None, start: int | None, end: int | None) -> str:
    window = (f"Only the part of the video from {clock(start or 0)} to {clock(end) if end is not None else 'the end'} "
              "is attached; timestamps are positions in the full video.") if start is not None or end is not None else ""
    return (
        "You are reading a tutorial video so that someone can rebuild exactly what it teaches. Write a build spec "
        "from what this video shows and says, following the structure and rules below to the letter. "
        f"{window}\n\nFocus: {focus or 'the whole build'}.\n\n"
        "Do not describe what tutorials like this usually contain. If the video does not show or say something, "
        "write 'not shown'. Use the six section headings exactly as given.\n\n"
        + SECTIONS.read_text(encoding="utf-8")
    )


def sample(url: str, key: str, models: list[str], text: str, start, end, fps: float, timeout: float):
    meta = {"fps": fps}
    if start is not None:
        meta["startOffset"] = f"{start}s"
    if end is not None:
        meta["endOffset"] = f"{end}s"
    body = {
        "contents": [{"role": "user", "parts": [
            {"fileData": {"fileUri": url, "mimeType": "video/*"}, "videoMetadata": meta},
            {"text": text},
        ]}],
        "generationConfig": {"temperature": 1.0},
    }
    errors = []
    for model in models:
        try:
            data = call("POST", f"{API}/models/{model}:generateContent", key, body, timeout)
        except Refused as exc:
            errors.append(f"{model}: {exc}")
            print(f"[gemini_review] {model} failed, trying the next model ({exc})", file=sys.stderr)
            continue
        parts = [p.get("text", "") for c in data.get("candidates", []) for p in c.get("content", {}).get("parts", [])]
        answer = "\n".join(p for p in parts if p).strip()
        if not answer:
            errors.append(f"{model}: empty answer ({data.get('promptFeedback') or 'no candidates'})")
            continue
        return model, answer, (data.get("usageMetadata") or {}).get("totalTokenCount")
    die(4, "every model failed:\n  " + "\n  ".join(errors) +
        "\nModel names change often: check https://ai.google.dev/gemini-api/docs/models and pass --model.")


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url", help="public YouTube URL")
    ap.add_argument("--start", help="window start: SS, MM:SS or HH:MM:SS")
    ap.add_argument("--end", help="window end (default for a whole video: 10:00, so the free tier stays cheap)")
    ap.add_argument("--whole", action="store_true", help="read the whole video, ignoring the 10-minute default end")
    ap.add_argument("--samples", type=int, default=2, help="independent reads (default 2)")
    ap.add_argument("--focus", help="what to concentrate on (default: the whole build)")
    ap.add_argument("--fps", type=float, default=1.0, help="frames per second Gemini samples (default 1; raise only for fast typing)")
    ap.add_argument("--model", help="one model name, skipping the automatic chain")
    ap.add_argument("--timeout", type=float, default=600.0, help="seconds per request (default 600)")
    ap.add_argument("--out", help="write here instead of stdout")
    args = ap.parse_args()

    if not YOUTUBE.match(args.url):
        die(2, "Gemini reads YouTube URLs directly; this is not one. For another site or a local file, use the "
               "Claude pass only (or upload through /watch --engine gemini, which sends the file to Google).")
    if args.samples < 1 or args.fps <= 0:
        die(2, "--samples must be 1 or more and --fps above 0")
    start, end = seconds(args.start), seconds(args.end)
    if end is None and not args.whole:
        end = (start or 0) + 600
    if start is not None and end is not None and end <= start:
        die(2, "--end must be after --start")

    key = load_key()
    models = model_chain(key, args.model)
    text = prompt(args.focus, start, end)
    window = f"{clock(start or 0)}–{clock(end) if end is not None else 'end'}"
    out = [f"# Gemini pass\n\n- Video: {args.url}\n- Window: {window} at {args.fps:g} fps\n"
           f"- Focus: {args.focus or 'the whole build'}\n- Read on: {time.strftime('%Y-%m-%d %H:%M')}\n"
           f"- Model chain: {', '.join(models)}\n"]
    for i in range(1, args.samples + 1):
        print(f"[gemini_review] sample {i} of {args.samples}", file=sys.stderr)
        model, answer, tokens = sample(args.url, key, models, text, start, end, args.fps, args.timeout)
        out.append(f"\n---\n\n# Sample {i} of {args.samples} ({model}"
                   + (f", {tokens:,} tokens" if isinstance(tokens, int) else "") + ")\n\n" + answer + "\n")
    result = "".join(out)
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(result, encoding="utf-8")
        print(f"[gemini_review] wrote {args.out}", file=sys.stderr)
    else:
        sys.stdout.write(result)


if __name__ == "__main__":
    main()
