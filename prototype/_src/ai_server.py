"""Local AI helper for the lojo prototype's answer editor.

The prototype is static HTML, so it can't hold an API key. This small server
keeps the key on your machine and calls Claude for these actions:

  write   - "Describe your answer": turn a rough note into a customer answer
  edit    - "Tell lojo what to change": apply an instruction to the current answer
  refine  - the chips: shorter / steps / friendly / grammar
  translate - an answer into one of the workspace's languages
  classify - which priority area a customer question belongs to (Review → Priority)

Run it (needs Python 3.10+):
  pip install anthropic
  export ANTHROPIC_API_KEY=sk-ant-...      # or: ant auth login
  python3 prototype/_src/ai_server.py      # listens on http://127.0.0.1:8787

The prototype calls it automatically; if it isn't running, the editor falls back
to the simple built-in rewrites.
"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import anthropic

PORT = 8787
MODEL = "claude-opus-5-5"
client = anthropic.Anthropic()  # ANTHROPIC_API_KEY, ANTHROPIC_AUTH_TOKEN or an `ant auth login` profile

SYSTEM = """You help a support team write answers their customers will read.
Rules for every reply:
- Return only the answer text itself. No preamble, no quotes, no notes to the editor.
- Markdown is fine (short paragraphs, "- " bullets, "1. " steps, **bold** for key facts).
- Keep every source marker like [1] or [2] exactly where the fact it supports stays.
- Never invent facts, prices, dates, policies or promises that the team did not give you.
  If the instruction needs a fact you don't have, keep the answer as it is on that point.
- Match the language of the existing answer (or of the note, when writing from scratch)."""

REFINES = {
    "shorter": "Make this answer noticeably shorter. Keep every fact a customer needs and every [n] marker.",
    "steps": "Rewrite this answer as a numbered list of clear steps (keep a one-line intro if it helps).",
    "friendly": "Make the tone warmer and friendlier, without adding new facts or making it much longer.",
    "grammar": "Fix spelling, grammar and punctuation only. Change nothing else.",
    "polish": "Polish this answer: clearer wording, smoother flow, correct grammar. Keep its length, structure, tone and every fact.",
    "formal": "Make the tone more formal and professional, without adding new facts or making it longer.",
}


def build_prompt(body):
    action = body.get("action")
    question = (body.get("question") or "").strip()
    text = (body.get("text") or "").strip()
    instruction = (body.get("instruction") or "").strip()
    q = f"Customer question:\n{question}\n\n" if question else ""
    if action == "write":
        return f"{q}The team's note on what the answer should say:\n{instruction}\n\nWrite the answer a customer will get."
    if action == "translate":
        lang = (body.get("language") or "").strip() or "French"
        return (f"Translate this customer-support answer into {lang}. Keep its meaning, tone and formatting, "
                f"and keep any [1]-style source markers exactly where they are. Return only the translation.\n\n{text}")
    if action == "refine":
        how = REFINES.get(body.get("kind"), instruction)
        return f"{q}Current answer:\n{text}\n\nInstruction: {how}\n\nReturn the full revised answer."
    return f"{q}Current answer:\n{text}\n\nThe team asks: {instruction}\n\nReturn the full revised answer."


CLASSIFY = """You sort customer questions for a support team into one area from a fixed list.
Reply with the area's exact name from the list and nothing else. If none of them fits, reply: none"""


def classify(body):
    areas = [a for a in (body.get("areas") or []) if isinstance(a, str) and a.strip()]
    question = (body.get("question") or "").strip()
    if not areas or not question:
        raise ValueError("classify needs a question and a list of areas.")
    response = client.messages.create(
        model=MODEL,
        max_tokens=64,
        system=CLASSIFY,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": "Areas:\n" + "\n".join("- " + a for a in areas) + "\n\nQuestion: " + question}],
    )
    if response.stop_reason == "refusal":
        raise ValueError("Claude declined this request.")
    pick = "".join(b.text for b in response.content if b.type == "text").strip().strip(".").strip('"')
    match = next((a for a in areas if a.lower() == pick.lower()), None)
    return match or "none"


def run(body):
    if body.get("action") == "classify":
        return classify(body)
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        system=SYSTEM,
        output_config={"effort": "low"},  # short editing tasks: keep it quick
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",  # if Claude declines, the API retries on a fallback model
        messages=[{"role": "user", "content": build_prompt(body)}],
    )
    if response.stop_reason == "refusal":
        raise ValueError("Claude declined this request.")
    return "".join(b.text for b in response.content if b.type == "text").strip()


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, payload):
        data = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_OPTIONS(self):
        self._send(204, {})

    def do_GET(self):
        self._send(200, {"ok": True, "model": MODEL})

    def do_POST(self):
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            self._send(200, {"text": run(body)})
        except anthropic.AuthenticationError:
            self._send(401, {"error": "No valid API key. Set ANTHROPIC_API_KEY or run `ant auth login`."})
        except anthropic.RateLimitError:
            self._send(429, {"error": "Rate limited. Try again in a moment."})
        except anthropic.APIStatusError as e:
            self._send(502, {"error": f"Claude API error {e.status_code}"})
        except anthropic.APIConnectionError:
            self._send(502, {"error": "Couldn't reach the Claude API."})
        except ValueError as e:
            self._send(422, {"error": str(e)})

    def log_message(self, fmt, *args):
        print("[lojo ai]", fmt % args)


if __name__ == "__main__":
    print(f"lojo AI helper on http://127.0.0.1:{PORT} using {MODEL}")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
