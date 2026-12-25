# The Sound Book: a style guide that keeps AI-made sound effects in one world

**Credit:** the idea for this guide came from Josh Rutz ([joshrutz.com](https://joshrutz.com)). Josh asked what kind of style guide keeps AI-made sound effects coherent. Claude ran the test and wrote this up. If you use or adapt it, please credit Josh Rutz and link to joshrutz.com.

**What backs it:** 228 test sounds from one free generator (TangoFlux), judged by software that listens. **No person has judged them, and Claude can't hear.** So trust your ears over this guide. What we tested and what we didn't is in the table near the end.

Lines marked **(tested)** come from the planned test. **(hint)** means we noticed it in the results afterwards. **(advice)** means our judgement or common practice, not tested.

## The idea

Put each rule where it can be held.

| What must stay the same | Where the rule goes | Why |
|---|---|---|
| What the sound *is* | **The request**, one short sentence: the event, then the world's name | Long requests with every rule in them lost the event: the listening software named it right 44 times in 100, against 81 for one short sentence **(tested)** |
| The world's flavour | **The same few words in every request**: a style name, or what things are made of | With the edit, sounds then suited their world's material 75 times in 100 with a style name and 89 with the material, against 50 when only the event was asked for **(hint)**. On a new world the two were equal |
| Length, tone, echo, loudness | **One fixed edit** for the whole world | The edit alone raised one-sentence sounds from 58 to 92 on matching their world **(tested, and expected: the edit gives them something in common)** |

So the style guide is mostly a list of settings, not a paragraph to paste.

## Template (copy from here)

Fill in the square brackets, and leave the brackets out. Keep one Sound Book per world.

```text
SOUND BOOK: [world], [project]

1. WORLD NAME (goes in every request, word for word):
   [two to four words: "rusty old submarine"]
   In reserve, what things are made of: [one short phrase: "thick rusted iron plate and steam pipes"]

2. EVENTS (one line each, the way you would say it to a person):
   [footsteps walking]
   [someone knocking three times]
   [...]

3. THE EDIT (goes on every sound, never changed for one sound):
   seconds:      [longest a sound may be]
   low_hz:       [where the body of the sound starts]
   high_hz:      [where its brightness ends]
   room_seconds: [how long the echo lasts: 0.1 a small dry room, 0.4 a room, 1 a hall, 1.8 a tunnel]
   room_amount:  [0.05 almost dry, 0.2 some, 0.5 very wet]
   loudest point: the same for all

4. MAY CHANGE: the event, how hard it is hit, how many times. Nothing else.

5. NOTES FOR PEOPLE (never sent to the generator):
   [distance, mood, what to avoid, sounds you like]
```

## How to write one

1. **Give the world a name people can hear.** "Rusty old submarine" brings sounds to mind; "Sector 7" doesn't **(advice)**.
2. **Keep the request to one short sentence.** Leave out the room, the distance, the envelope, the tone and the list of things to avoid. We put all of those in, in words and in numbers, and both cost the event **(tested)**. We tested them together, so we don't know which one does the harm.
3. **Set the edit once, on two or three sounds, by ear.** Then lock it **(advice)**.
4. **Make two or three tries of each sound and throw out the bad ones.** Of our 108 sounds from short requests, 8 came out as silence; seven of those were the whoosh. None of the 120 from long requests did **(hint)**.
5. **Run every sound through the edit**, also the ones that already sound right. That is what makes them match **(tested)**.
6. **Play each finished sound alone and ask what it is.** If you can't tell a splash from a knock, make it again. Matching is the easy half **(advice)**.
7. **Don't start the generator from an approved sound** unless you want variations of that sound. It gave the best match of all (100 in 100) and the worst events (31 in 100) **(tested; too close to call against the long request it was sent with)**.

## The request

> Sound effect of [event], [part 1] style.

For example: *Sound effect of someone knocking three times, rusty old submarine style.*

**In reserve,** if a world's sounds feel generic: *Sound effect of someone knocking three times. Material: thick rusted iron plate and steam pipes.* This form won under the rule we set before the test. We put the plain sentence first because, with the same edit, it did as well in the main test, and both listening programs named more of its sounds on a new world. They disagreed about which matched better there **(hint)**.

Both are the exact forms we tested. The page of advice we compared it with ([Cliprise's workflow](https://www.cliprise.app/learn/guides/best-practices/text-to-sound-effects-workflow)) has useful fields for a person's cue sheet. Our result only says not to send them all to this kind of generator.

## The edit

[`sound_finish.py`](sound_finish.py) does it for a whole folder. It is the edit we tested. It keeps the loudest stretch of each sound, filters it, adds the same echo to all, fades the end and sets the loudness.

```text
pip install numpy scipy soundfile
python sound_finish.py world.json raw_sounds/ finished_sounds/
```

It reads WAV and FLAC, so convert MP3 files first. `world.json` holds the five numbers of part 3, and nothing else (the loudest point is built in):

```json
{"seconds": 4.0, "low_hz": 100, "high_hz": 900, "room_seconds": 1.8, "room_amount": 0.5}
```

The four worlds we used:

| World name we used, and its material | seconds | low_hz | high_hz | room_seconds | room_amount |
|---|---|---|---|---|---|
| wooden toy box; small hollow blocks of dry wood and felt | 1.5 | 600 | 2500 | 0.1 | 0.05 |
| rusty old submarine; thick rusted iron plate and steam pipes | 4.0 | 100 | 900 | 1.8 | 0.5 |
| crystal cave; thin glass and ice crystals | 3.0 | 3000 | 8000 | 1.0 | 0.35 |
| paper theatre; thin crumpled paper and stiff cardboard | 2.0 | 2000 | 5000 | 0.4 | 0.2 |

The filter is gentle: it starts at half of `low_hz` and ends at one and a half times `high_hz`. In an audio editor, the same thing is one saved chain: trim, high-pass, low-pass, reverb, normalise. The chain must be the same for every sound of the world **(advice)**.

**A warning.** The edit can hurt too. It may cost about 11 points on naming the event (too close to call). If a sound stops being itself, widen `low_hz` and `high_hz` for the whole world, not for that sound **(advice)**.

## What the test could and couldn't tell

| Habit | What we saw | How sure |
|---|---|---|
| **One plain sentence plus one fixed edit** (what we recommend) | Match 92, right event 69. On a new world, 75 and 67 | The edit's gain on matching is tested and clear. Keeping more events than a long request (69 against 44) is "probably", in all three worlds, and a comparison we made afterwards. On the new world a second program disagreed: it gave this 42 for matching and 58 for the right event, against 58 and 67 for the long request |
| Event and material, plus the same edit | Match 86, right event 69. On a new world, 67 and 33 | Won under our rule. Against a long request it was probably better at keeping the event, but not in the crystal cave, and it was worse on the new world (33 against 50) |
| One plain sentence, no edit | Match 58, right event 81. On a new world, 42 and 83 | Tested |
| Long request with every rule in words | Match 92, right event 44. On a new world, 58 and 50 | Tested. Lost events, clearly |
| Long request with numbers in it | Match 81, right event 44 | Tested. Numbers did not help |
| Long request plus an approved sound to start from | Match 100, right event 31 | Tested. The loss against the long request alone is too close to call |

"Match" is how often a sound sat closest to the other sounds of its own world, out of three worlds. Guessing gives 33. "Right event" is how often the software picked the event from six names. Guessing gives 17. The new world was scored among four, so guessing gives 25 there, and it had only 12 sounds a row.

## What we don't know

- How any of this sounds to a person. The software may also be thrown by unusual sounds that a person would accept.
- Other generators. A commercial one may follow long requests better. Test yours: ask for the same splash with a short request and a long one, and compare.
- Which part of a long request does the harm: its length, or one of its lines.
- Loops, music, voices, or long scenes with several sounds. Each of our sounds was one event of up to four seconds.
- The generator's licence allows non-commercial research only. Check the licence of the one you use before you ship its sounds.
