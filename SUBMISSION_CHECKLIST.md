# Submission Checklist — One Line: The Funniest Excuse for Being Late to Work

Bounty: `u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61`
Owner: ahmadsantuy · Referral: wsp2r65s · Free entry, $2, 10 paid places
Deadline: 2026-12-20T09:30Z (17:30 WITA)

## Final entry (exact)

> LateLine writes a boss-ready late excuse in 3 seconds: 40 lines, delay slider, one-tap Slack send. 'I snoozed 7 alarms and waved at my bus.' Download free.

- Characters: **155 / 160** (sponsor brief limit)
- Bytes written to `entry.txt` (UTF-8 + trailing newline): **156 / 160**
  (byte-length guard in `main.py` asserts `len((LINE + "\n").encode("utf-8")) <= 160`)
- Gate: UTF-8 text, 155 characters, within the sealed 1–500 character gate,
  not only white space. One line, one entry.

## Compliance checklist — every rule mapped to the final entry

Penegasan Ahmad (21:37 WITA): ikuti perintah tugas juri persis, tidak boleh
keluar dari aturan brief/kriteria juri. Target menang, tanpa jaminan hasil.
Entri yang melanggar satu aturan pun tidak diajukan.

### Sponsor brief

| Rule | How the final entry complies | Evidence |
|---|---|---|
| One line | Single line of text, no internal newline; only the file's trailing newline | `entry.txt` = 1 line + `\n` |
| Funniest excuse for being late to work | Embedded excuse is self-incriminating and visual: the speaker snoozed repeatedly, then waved at the bus they missed | `'I snoozed 7 alarms and waved at my bus.'` |
| At most 160 characters | 155 characters | Count above; guard asserts ≤160 bytes incl. newline |
| One entry per account | This package is the single entry for @ahmadsantuy | One `main.py`, one `entry.txt` |
| Free entry, no code required by sponsor | Program only writes the text; no fee, no secrets, no network | `main.py` stdlib only |

### Sealed gate

| Rule | Compliance |
|---|---|
| `/output/entry.txt` UTF-8, 1–500 characters, not only white space | 155 UTF-8 characters of real text |
| Program writes to the output dir, deterministic | `os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")`, mode `0644`, same bytes every run |

### Judge brief — App Store listing editor, criteria in order

| # | Criterion | How the final entry complies | Evidence |
|---|---|---|---|
| 1 | Reads as a real App Store description, opening with what the app does, staying in store-listing voice; non-description text loses to any description | Opens with the app name + what it does, and never leaves listing voice: features, sample output, download call | "LateLine writes a boss-ready late excuse in 3 seconds: … Download free." |
| 2 | Core benefit obvious within the first sentence | First sentence alone says the benefit: a boss-ready late excuse, fast | "LateLine writes a boss-ready late excuse in 3 seconds" |
| 3 | Concrete about what the app lets you do, no vague filler | Named mechanism and numbers, no filler adjectives: a library size, a control, a send target | "40 lines, delay slider, one-tap Slack send" |
| 4 | Clear flow, scannable on a phone, short sentences / short feature list | Three short beats: pitch + feature list, quoted sample, closer; colon + comma list scans in one glance | Sentence lengths 98 / 41 / 14 characters |
| 5 | Fresh and specific, closing inviting download | Specific self-incriminating sample (7 alarms, waved at the bus) instead of a cliché, then an explicit download invitation | `'…waved at my bus.' Download free.` |

No rule is traded off against another: the excuse (sponsor brief) is the
sample output inside the listing (judge brief), so the same 155 characters
satisfy both briefs at once.

## Tournament summary (24 fresh candidates)

Killed outright: any candidate over 160 characters (1), any that read as a
bare excuse with no App Store voice, any whose first sentence hid the benefit
("saves your job", "makes being late sound planned"), and any with a label or
abstract closer instead of a download invitation / concrete image.

Top candidates after head-to-head + density round (numbers, named mechanism,
excuse image, closer):

1. **Winner (155 chars)** — "LateLine writes a boss-ready late excuse in
   3 seconds: 40 lines, delay slider, one-tap Slack send. 'I snoozed
   7 alarms and waved at my bus.' Download free."
   Densest ledger (3 seconds / 40 lines / 7 alarms), three concrete features
   (library, delay slider, one-tap Slack send), benefit complete in the first
   clause, excuse is self-incriminating with a concrete closing image inside
   the quote, closer is a plain download invitation.
2. **Runner-up (151 chars)** — "ExcuseMe turns 9:12 panic into a sent excuse:
   40 lines, traffic alerts, boss-tone slider. 'My toddler hid one shoe in
   the fridge again.' Download free."
   Loses because the benefit ("a sent excuse") is vaguer than "boss-ready
   late excuse", the excuse blames the toddler instead of incriminating the
   speaker, and "traffic alerts" is a feature the shopper cannot act on.
3. **Third (152 chars)** — "LateLine writes a boss-ready excuse for being
   late in 3 seconds: pick 5-40 minutes, tone, send. 'I snoozed 7 alarms
   and waved at my bus.' Download free."
   Same excuse, but "pick … tone, send" is a vaguer mechanism than the
   winner's named delay slider + one-tap Slack send, so it loses criterion 3.
4. Others killed for: fake-receipt features that read as dishonest tooling
   rather than a listing ("fake traffic map", "fake receipts"), excuse images
   with no self-incrimination (goose/swan/lift), benefit buried after a colon,
   or closers that were labels ("Get it free" with no download verb after a
   weaker pitch).

Internal tournament result only means the winner passed my screen against
the brief and judge criteria; it is not a prediction against the full field.

## Build / grader checklist

- [x] Fresh build; no old package files read
- [x] `main.py` writes `entry.txt` to
      `os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")`
- [x] Mode `0644`, deterministic bytes
- [x] Byte-length guard `len((LINE + "\n").encode("utf-8")) <= 160`
      (added by file-tool edit in a separate message from the initial write)
- [x] README with owner ahmadsantuy, referral wsp2r65s, three live badges
- [x] LICENSE MIT
- [x] Grader-style test from a different cwd with `python3 -P -s`
- [x] Local `git init` + commit
- [ ] GitHub repo / bundle / submit — parent agent's job, not done here
