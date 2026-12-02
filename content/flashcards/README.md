# APUSH flashcards

Deck: `apush-flashcards.jsonl` — one JSON object per line, UTF-8.
Validator: `validate_flashcards.py` (read-only; run `python3 content/flashcards/validate_flashcards.py`).

## Record format

Adapted from the SAT source-deck shape (term records staged for the app
build), extended with a significance line and theme codes:

| Field | Meaning |
|---|---|
| `id` | `apush-u<unit>-l<lesson>-<slug>`, e.g. `apush-u3-l2-stamp-act`. Unique. |
| `kind` | `term` (a term, event, person, or doctrine) or `theme` (a period-theme card; slug starts `theme-`). |
| `unit` / `period` | 1–9 (APUSH units are periods). |
| `lesson` | Home lesson id, e.g. `apush-u3-l2`. Must exist under `content/lessons/`. |
| `front` | Student-visible prompt: the term or event name (theme cards name the theme and period). |
| `back` | Student-visible definition: what it was, with dates and actors. |
| `significance` | Student-visible "why it matters" line: the consequence or exam use. |
| `themes` | Course theme codes the card serves: NAT, WXT, GEO, MIG, PCE, WOR, ARC, SOC. |
| `difficulty` | `easy` / `medium` / `hard`. |

## Coverage

271 cards: 226 term cards + 45 theme cards. Every lesson has 5 term cards
drawn from its key terms plus 1 theme card tying a course theme to that
lesson’s slice of the period (Period 7 carries 31 cards; all other periods
30). Theme-code usage across the deck: PCE 118 · SOC 70 · WXT 67 · WOR 55 ·
ARC 40 · GEO 37 · NAT 20 · MIG 19.

## App integration (code-side note)

The app build does not consume this deck yet: the AP normalizer returns an
empty flashcard list. To ship the deck, the normalizer needs a loader
mirroring the SAT flashcard section:

1. Read `content/flashcards/apush-flashcards.jsonl`.
2. For each record, resolve the section/domain/skill from the existing
   APUSH unit map by `unit`, and the canonical lesson id from the record's
   `lesson` via the existing lesson-id map. Fail the build on any
   unresolvable unit or lesson.
3. Emit a canonical flashcard: id from the standard flashcard-id maker
   (`apush:<section>:FC-<record id>`), `category` = `concept`,
   `difficulty` as given, `front.prompt` = `front`,
   `back.coreAnswer` = `back`,
   `back.bulletPoints` = `[{label: "Why it matters", text: significance}]`,
   `standards` = the record's theme codes as `Theme <code>`,
   `tags` = [`term` or `theme`].
4. Fill each lesson's linked flashcard ids from the cards homed to it.

The build's existing flashcard gate (schema validation plus
section/domain/skill/lesson existence and id uniqueness) then applies
unchanged. `validate_flashcards.py` simulates that mapping locally.
