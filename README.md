# Game design Law Book

A template for starting a game design document that an LLM can read, keep correct and add to.

Most design documents are organised by topic. A Law Book is organised by what depends on what. Each
decision gets a number and one home, and lists what it leans on and what it holds up. When one thing
changes, the document says what else has to change.

## Start a new game

1. Click **Use this template** on GitHub, or copy `design.md` and `LAW_BOOK.md` into your game's repo.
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

## Files

| File | What it is |
|---|---|
| [`design.md`](design.md) | The blank design document. Fill in every `<placeholder>`. |
| [`LAW_BOOK.md`](LAW_BOOK.md) | The rules, an example, the prompts, and where it still slips. |

## Does it work?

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

The idea came from **Josh Rutz** ([joshrutz.com](https://joshrutz.com)), who asked how a game design
document should be laid out so AI can understand, maintain and expand it. Claude designed and tested
the layouts. If you reuse this, please credit Josh Rutz.
