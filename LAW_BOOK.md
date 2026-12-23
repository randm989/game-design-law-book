# How to write and keep a Law Book

A Law Book is one design document, laid out so an LLM can read it, keep it correct and add to it.
The blank one is [`design.md`](design.md). This file is the guide, for you and for the LLM.

## 1. The idea

A game is a set of decisions that lean on each other. So the document is organised by what depends
on what, and not by topic.

- **A law** is one decision you made. It has an ID, and it is written in exactly one place.
- **A derived law** is a value that follows from other laws. It shows its working.
- **Links** say what each law leans on and what it holds up.
- **Open** holds what you have not decided, so nobody guesses.

The key habit: **keep the numbers you chose apart from the numbers you worked out.** If a document
says "a settle costs 12, which is 2 a second", an editor can't tell which number is yours.

> **Example (a test game):** the order was "settling an exhibit should take eight seconds of
> purring, not six". Only R1 was ordered to change. R4 is the designer's own number, so it stayed.
> D11 is worked out, so it moved.
>
> - **R1.** To settle an exhibit, purr for 8 seconds. (shortened)
> - **R4.** A settle uses 12 purr.
> - **D11.** Purr used while purring = R4 / R1 = 12 / 8 = 1.5 a second.

## 2. How to write one

1. Write one decision per law, with exact numbers, and the reason if there is one.
2. Never state a number outside its home, except in a derived law's working.
3. End every law with **leans on** and **holds up**. The two must mirror: if T1 holds up D1, then
   D1 leans on T1.
4. If a number follows from others, it is a derived law. Show the sum.
5. *(untested)* Start a law with "Limit:" when it must never be broken.
6. *(untested)* Write a derived law so the answer comes out at the end: "beds needed = rent / profit
   per bed, rounded up = 8 / 2 = 4". A sum that starts from the answer can go stale and still look
   right.

## 3. Prompts

These are close to the ones we tested. Replace the parts in angle brackets.

**Write it from rough notes**

> notes.txt has my raw notes for a game. LAW_BOOK.md says how the document must be organised, and
> design.md is the blank template. Fill in design.md. Carry over every decision, number, reason,
> limit and undecided matter. Do not invent decisions that are not in the notes; put gaps in Open.
> When finished, check it once against the notes and fix what is missing or wrong.

**Change something**

> design.md is a game's design document. Edit it so that it is correct, complete and up to date
> after these changes: <changes>. Everything in it must be true of the changed game. Leave
> everything that is not affected as it is.

**Add a system**

> design.md is a game's design document. Design this new system and add it: <what you want, and what
> the AI should decide>. It must fit the game as designed. Update what is affected and leave the
> rest as it is.

**Check it after a big change** *(untested)*

> design.md is a game's design document. The version before the last change is <old file>. List
> every law that disappeared without being ordered to, every limit whose wording changed, every link
> that points to a missing law or runs only one way, and every derived law whose sum no longer
> matches its inputs. Do not fix anything yet.

## 4. Where it still slips

Read the diff after each change, and look for these. All three happened in testing.

- **A stale sum that looks fine.** Rent dropped to 8, but a derived law still said five beds were
  needed when four were enough. The rent law pointed to it, and the editor left it anyway.
- **A rewritten limit.** An order clashed with "passengers never enter the staff car", and the editor
  changed the limit to fit. If your order breaks a limit on purpose, say so.
- **A lost fact.** When a system was cut, two documents also lost a small fact that should have
  stayed.

## 5. Limits of what we know

Law Books were tested at about 5,000 to 6,000 words, with no art, code or team around them, and only
with Claude models. Rules and prompts marked *(untested)* are our best guesses from what went wrong.
