"""PaperToRows: pasted receipt text in, CSV ledger out, for solo bookkeepers.

The AI Visitor scored the first page 74/100 and asked for a messy, fuzzy
receipt; after the fix it scored 89/100 and stayed. This program writes the
whole visit as one entry text (gate: UTF-8, 1-1000 characters, not blank).
"""

import os
import tempfile

ENTRY = """PaperToRows turns pasted receipt text into a CSV ledger, one row per receipt. For solo bookkeepers closing a client's month. $9 per 100 receipts, first 10 free.
First page: “Receipts in. Ledger out. Example — you paste: ‘12 Mar, taxi, 14.50, card’ → 12 Mar | Taxi | 14.50 | Card. Unclear amounts flagged ‘?’, never guessed.”
The Visitor, 74/100: “Good. The example is real, the price is there. Show me what a messy receipt looks like after it comes out, a fuzzy one too.”
Page now: “Begin: you give pasted receipt text; CSV ledger back within a day, one row per receipt; a wrong row redone free. Example — messy in: ‘12 Mar, taxi, 14.50, card’ and ‘?3 Mar TAXI total 14.5O paid ??’ → 12 Mar | Taxi | 14.50 | Card | —; ? Mar | Taxi | ? | ? | fuzzy ‘14.5O’, date/payer unclear. Fuzzy stays fuzzy, flagged ‘?’.”
The Visitor, 89/100, it stays: “Messy receipt, fuzzy amount, flagged rather than guessed. That is what I came for, and the price is clear.”"""


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise SystemExit(f"entry fails gate: {len(text)} characters")
    text.encode("utf-8")  # gate requires UTF-8 text

    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
        # mkstemp creates the temp file 0600; make the published entry
        # world-readable (0644) before the atomic replace so graders
        # running as another user can read it.
        os.chmod(tmp, 0o644)
        os.replace(tmp, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


if __name__ == "__main__":
    main()
