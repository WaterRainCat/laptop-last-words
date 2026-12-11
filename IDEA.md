# IDEA — The Funniest One-Line Thing Your Laptop Said Before Dying

## The line

> I died doing what I loved: overheating.

39 characters, one sentence, one line.

## Why this line

The setup is the classic deathbed epitaph — "died doing what I loved" —
which the reader's brain auto-completes with something noble (flying,
racing, saving others). The punchline swaps in the one thing a laptop
actually does its whole life: overheat. The twist lands on the last word,
needs no explanation, and is funny on the first read.

## How it scores against the judge's brief

1. **Truly a dying laptop's last words.** First person, past tense, spoken
   at the moment of death — not a narrator describing a laptop, and not a
   human line with "laptop" pasted on.
2. **Funny on first read.** The epitaph setup is familiar; the payoff
   ("overheating") is a blunt absurdity, not a pun that needs decoding.
3. **A distinct laptop voice.** Resigned and a little proud — the laptop
   isn't begging for a charger or panicking, it's owning its flaw as its
   life's work.
4. **Short and sharp.** 39 characters. Nothing in the line exists except
   to set up and pay off the punchline.
5. **Fresh, not stock.** No charger, no "save your work", no light at the
   end of the tunnel, no spinning beach ball. Overheating is the laptop's
   own lifelong habit, not a generic low-battery prop.

## Lines considered and rejected

- "Delete my browser history. Actually — too late." Funny, but browser
  history is a well-worn gag and the line is really about the user, not
  the laptop.
- "Tell the charger I loved it. Tell the update I forgive it." Too long,
  too sentimental, and "charger" is exactly the stock prop the brief warns
  against.
- "I'm not dying. I'm just... buffering." Short, but "buffering" as a
  euphemism for dying is a pun that lands softer and says nothing specific
  about this laptop's life.
- "Turns out I wasn't a laptop. I was a space heater with Wi-Fi." Decent
  absurdity, but it reads as a narrator's observation rather than last
  words spoken by the laptop itself.

## Implementation

`main.py` (Python 3.13 standard library only) validates the line against
the rules — non-blank, single line, 1–120 characters, exactly one sentence,
carrying the laptop-specific detail "overheating" — then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), atomically, and reads
it back to verify what landed on disk.
