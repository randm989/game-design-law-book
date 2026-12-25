# Game design Law Book

A template for starting a game design document that an LLM can read, keep correct and add to.

Most design documents are organised by topic. A Law Book is organised by what depends on what. Each
decision gets a number and one home, and lists what it leans on and what it holds up. When one thing
changes, the document says what else has to change.

Your game will also need a trailer or a cutscene. For that there is [`SHOT_SHEET.md`](SHOT_SHEET.md),
a guide to AI videos whose shots belong together. If AI will draw your characters, there is
[`LOOK_BOOK.md`](LOOK_BOOK.md), a style guide that helps them stay the same. If AI will write your
music, there is [`SCORE_BOOK.md`](SCORE_BOOK.md), which helps it sound like one world.

## Start a new game

1. Click **Use this template** on GitHub, or copy `design.md` and `LAW_BOOK.md` into your game's repo.
   Take `SHOT_SHEET.md` too if you plan to make videos, and `LOOK_BOOK.md` if AI will draw your
   characters, and `SCORE_BOOK.md` if AI will write your music.
2. Put your raw notes in `notes.txt`. Rough is fine: decisions, numbers, reasons, things that must
   never happen, and things you haven't decided.
3. Give your LLM this prompt:

   > notes.txt has my raw notes for a game. LAW_BOOK.md says how the document must be organised, and
   > design.md is the blank template. Fill in design.md. Carry over every decision, number, reason,
   > limit and undecided matter. Do not invent decisions that are not in the notes; put gaps in Open.
   > When finished, check it once against the notes and fix what is missing or wrong.

4. Read the result. Check that every limit is there, and that Open holds only what you really
   haven't decided.
5. Replace this README with one for your game. Replace `LICENSE` too, unless you want your game under
   the MIT license.

From then on, `design.md` is your game's design. The prompts for changing it and adding to it are in
[`LAW_BOOK.md`](LAW_BOOK.md).

## Make a video for it

Write one prompt that asks for all the shots, instead of making each shot as its own clip. In our test
of 20 short films, 2 of 30 cuts showed a slip when the shots were made together, against 21 of 30 when
they were made apart. That was one video model, 16-second films and AI judges.

[`SHOT_SHEET.md`](SHOT_SHEET.md) has the template to fill in, the prompts, a real example and what we
didn't test. [Watch the films side by side](https://joshrutz.com/experiments/ai-film-shots.html).

## Keep a character the same

Make one picture that shows the character close up and from every side. Check it against your written
facts, then send both with every request. In our test, judges scored "same character" 72 out of 100
with such a picture and 49 with full written guides alone. That was three invented characters, one
company's models and AI judges.

[`LOOK_BOOK.md`](LOOK_BOOK.md) has the template, the prompts, how to describe movement, smoke and
light, and what we didn't test.

## Keep the music in one world

Send the theme tune as notes, not as words, and send one approved clip as the sound. In our test, the
tune turned up in 65 of 72 pieces when sent as notes, and in 1 of 72 when its notes were named in the
prompt. The catch: every full guide we tried lost much of the scene's mood. That was one small free
model, six invented worlds, and software doing the listening.

[`SCORE_BOOK.md`](SCORE_BOOK.md) has the template, what to do if your tool takes only words, and what
we didn't test.

## Files

| File | What it is |
|---|---|
| [`design.md`](design.md) | The blank design document. Fill in every `<placeholder>`. |
| [`LAW_BOOK.md`](LAW_BOOK.md) | The rules, an example, the prompts, and where it still slips. |
| [`SHOT_SHEET.md`](SHOT_SHEET.md) | How to prompt an AI video so its shots match, with a template. |
| [`LOOK_BOOK.md`](LOOK_BOOK.md) | A style guide for AI pictures and clips: character, look, light, effects and movement. |
| [`SCORE_BOOK.md`](SCORE_BOOK.md) | A style guide for AI music: theme tune, tempo and sound. |

## Does the Law Book work?

We tested five layouts on six invented games, with four rounds of LLM edits each. These are the
mistakes we found in the finished documents.

| Layout | Mistakes |
|---|---|
| **Law Book** | **6** |
| Law Book plus short play scenes | 12 |
| Ordinary chapters | 16 |
| Organised by why each thing exists | 16 |
| Organised by moments of play | 20 |

That's a good sign, not proof. Most of the gap to ordinary chapters comes from one game.

## Credit

All four ideas came from **Josh Rutz** ([joshrutz.com](https://joshrutz.com)), who asked how a game design
document should be laid out so AI can understand, maintain and expand it, what keeps the shots of an
AI video coherent, and what kind of style guide keeps AI-made characters and style the same, and
then the same for music. Claude designed and ran the tests. If you reuse this, please credit Josh Rutz.
