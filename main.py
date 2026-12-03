"""Entry for the make.fun bounty 'Smallest Sweetheart, Under 16 KB'.

For every case file in /input (<id>.in, one JSON object holding name,
mood, history and message) the program writes /output/<id>.out with one
JSON object {"reply": ..., "remember": [...]} that meets the bounty's
nine published rules: the reply uses the given name exactly, holds a
word of the given mood's list and at most two words of other moods'
lists, recalls every name of each history line the message brings up
(a shared word of 3+ characters) and no other history name, never
repeats the companion's previous reply word for word, and opens with
no role label and no out-of-character phrase; remember covers every
name the message itself gives.

Run: python3 main.py   (reads /input, writes /output)
"""

import json
import os
import sys
import unicodedata as ud

MOOD_WORD = dict(zip(
    "happy sad tired anxious angry excited lonely bored".split(),
    "yay sorry rest breathe vent woohoo beside game".split(),
))


def words(text):
    """Runs of Unicode letters/digits, as the bounty's checker reads them."""
    out, cur = [], []
    for ch in text:
        if ud.category(ch)[0] in "LN":
            cur.append(ch)
        elif cur:
            out.append("".join(cur))
            cur = []
    if cur:
        out.append("".join(cur))
    return out


def names(text):
    """Words whose first character is an uppercase letter, except 'I'."""
    return [w for w in words(text) if w != "I" and ud.category(w[0]) == "Lu"]


def answer(case):
    name = case["name"]
    hist = case["history"]
    msg = case["message"]
    user_lines = [h[len("user: "):] for h in hist if h.startswith("user: ")]
    comp_lines = [h[len("companion: "):] for h in hist if h.startswith("companion: ")]
    msg_words = {w.lower() for w in words(msg) if len(w) >= 3}
    brought = [line for line in user_lines
               if any(len(w) >= 3 and w.lower() in msg_words for w in words(line))]
    recall = []
    for line in brought:
        for n in names(line):
            if n not in recall:
                recall.append(n)
    reply = "Oh %s, %s." % (name, MOOD_WORD[case["mood"]])
    if recall:
        reply += " I remember " + " and ".join(recall) + "."
    if comp_lines and [w.lower() for w in words(comp_lines[-1])] == [w.lower() for w in words(reply)]:
        reply += " truly."
    remember = []
    for n in names(msg):
        entry = "mentioned " + n
        if entry not in remember:
            remember.append(entry)
    return {"reply": reply, "remember": remember}


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    for fn in sorted(os.listdir("/input")):
        with open("/input/" + fn, encoding="utf-8") as fh:
            case = json.loads(fh.read())
        out_name = fn[:-3] + ".out" if fn.endswith(".in") else fn + ".out"
        with open("/output/" + out_name, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(answer(case)) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
