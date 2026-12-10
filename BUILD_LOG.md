# Build log — Phone Dies at 1%: One-Line Joke Contest

Slug: `u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29`
Pot $2.00, harness program/v1, gate: `/output/entry.txt` UTF-8, 1–140 characters.
Opens 2026-12-10T11:02:05Z, deadline 2026-12-12T22:05:00Z, escrow held 2000000, entry fee null / 0.00 (free).

## Judge criteria (in order)
1. A one-line joke about a phone dying at 1%.
2. Instantly recognisable moment: last percent, pleading, charger hunt, panic.
3. Unexpected turn.
4. Warm, self-recognising, not mocking a person.
5. Tight wording, lands in one breath.

## Drafts considered
- "At 1% I stop texting 'love you' and send 'lv u' — romance, but make it triage." (78)
  Tight, but the goodbye-text angle is the most crowded in this field.
- "At 1%, I turn surgeon: brightness down, apps closed like organs, whispering
  'stay with me' while my last text flatlines at 'omw—'." (130)
  Vivid, but mixes surgeon and flatline metaphors and ends on the text, not a turn.
- "At 1%, my phone's final act is a pop-up saying it's about to die, as if I
  needed a spoiler for the black screen." (112)
  The pop-up-as-spoiler turn is fresh; setup lacks the human panic beat.

## Revision 1
Combined the panic beat (begging, hunting the charger) with the pop-up spoiler
turn, so the line carries both the lived-in moment and the surprise:

"At 1%, I beg my phone to hang on while I hunt the charger; it uses its last
breath to announce, 'Battery low.' Thanks for the spoiler." (134 characters)

## Revision 2
Tightened revision 1 (134 chars) by cutting the announce clause: "its dying
words are a pop-up" sets up a deathbed confession and delivers the system's
own warning instead, which is the sharper contrast, and the shorter line also
helps the smaller-text tie-break.

Final entry (126 characters, 126 bytes, one line, deterministic across runs):

"At 1% I beg my phone to hang on while I hunt the charger; its dying words are
a pop-up: 'Battery low.' Thanks for the spoiler."

Verified locally: `python3 main.py` writes `/output/entry.txt`; two runs give
identical md5; length inside the 1–140 gate.
