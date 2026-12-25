# The Score Book: a style guide that keeps AI-made music sounding like one world

**Credit:** the idea for this guide came from Josh Rutz ([joshrutz.com](https://joshrutz.com)), who asked how to write a style guide that keeps AI-made assets coherent, and then asked the same question about music. Claude ran the test and wrote this up. If you use or adapt it, please credit Josh Rutz and link to joshrutz.com.

**What backs it:** 252 test clips of 12 seconds, for six invented worlds, made with one small free model (Google's Magenta RealTime 2, small) and scored by software. Nobody has listened to them for the scores. The result about theme tunes is strong for this model. The rest is weaker, and marked so.

Lines marked **(tested)** come from the planned test. **(hint)** means we noticed it afterwards. **(advice)** means our judgement or common practice, not tested.

## The idea

Put each rule where the model can hold on to it. Music needs more than words.

| What must stay the same | Where the rule goes | Why |
|---|---|---|
| The theme tune | **Notes** (MIDI, or whatever note or melody input your tool has) | Written as note names (without their lengths), the tune turned up in 1 of 72 clips. Sent as notes, in 65 of 72 **(tested)** |
| The tempo | **The same notes, on a beat grid** | With "100 bpm" in words, 14% of clips had the right tempo, about what luck gives. With notes, 68% by our planned measure **(tested)**. Reading the speed of the tune itself gave 65 of 72 **(hint)** |
| The sound: instruments, room, recording | **An approved clip**, sent as the sound reference | Sameness of sound: 82 out of 100 with a clip, 58 with full written guides, 41 with one sentence **(tested)** |
| The mood of a scene | **Nothing we tried held it well** | Every full guide lost most of it. See "The catch" |

## The catch: the mood gets lost

A one-sentence prompt followed the scene best: 83 out of 100, where 50 is chance. (Part of that is built in: its request is mostly scene words, and our notes were the same in every scene.) The full recipe here scored 54, close to chance. We tried letting the scene words pull twice as hard: the sound fell apart (76 to 45) and the mood hardly moved (54 to 59, can't tell) **(hint)**.

So use this guide to keep a world recognisable. Get the mood another way **(advice)**:

- Approve one clip per mood (calm, tense, big), all from the same world, and send the one that fits.
- Change the notes, not the words: the same tune slower, lower, thinner or in minor for a sad scene.
- Set loudness and layers in the edit.

## Template (copy from here)

Fill in the square brackets, and leave the brackets out. Keep one Score Book per world. We tested parts 1 to 4 without the extra clips, the hook and the tempo changes. Those, and parts 5 and 6, are **(advice)**.

```text
SCORE BOOK: [world], [project]

1. SOUND CLIP: [file name], [8 to 10] seconds. Approved by [who] on [date].
   Extra clips by mood, if any: calm [file], tense [file], big [file].

2. SOUND IN WORDS (to make the clip, and for tools that take no clip)
   genre: [genre]; instruments: [two or three, named exactly]; mood: [two words];
   mix: [close or far, dry or echoing, clean or worn]; tempo: [N] bpm; key: [key]

3. THEME: [file name].mid, [8] beats, [6 to 9] notes.
   Notes: [beat, length in beats, pitch] for each note
   Hook: [the 3 or 4 notes that must never change]

4. TEMPO: [N] bpm. Allowed for special scenes: [half, double, or none]

5. SCENES: for each one, what changes in the notes and which clip to send
   calm:  [clip], [theme slower / thinner / as written]
   tense: [clip], [low notes only / hook only / broken up]
   big:   [clip], [theme doubled / full chords]

6. NEVER: [instruments, sounds or habits that break the world]
```

## How to write one

1. **Write part 2 first,** as labelled fields. The layout made no steady difference in our test (labelled fields against one long sentence: can't tell).
2. **Make four clips from part 2, without a scene, and approve one.** Our test picked the one most like the other three, by software. You should pick by ear **(advice)**.
3. **Trim the clip to what your tool reads.** Ours reads 10 seconds at a time, so a 12-second clip would have counted as half silence. Check your tool's limit **(advice)**.
4. **Write the theme as notes, not as words.** Keep it short and plain. Our software tempo finder misread one theme with a dotted rhythm, so we simplified it.
5. **Send the clip and the notes with every request.** A second try is a new request **(tested against leaving them out)**.
6. **Leave room round the tune.** We told the model to play nothing else close to the tune's pitch and left low and high notes free. In practice runs that kept the tune clear without thinning the music **(hint)**.
7. **Keep the scene words light.** We gave them a quarter of the pull. Half was too much **(hint)**.
8. **Check every new piece:** is the tune there, at the right speed, and would you know the world with your eyes shut? **(advice)**

## If your tool takes only words

Many music tools do. Then:

- Use part 2 in full, word for word, every time. It beat one sentence on sameness of sound, 58 to 41 **(hint: a comparison we had not planned)**.
- Don't count on a tune or a tempo you write down. In our test they were ignored.
- If the tool has a "use this song as a reference", "persona" or "cover" button, that is your sound clip **(advice; not tested)**.
- If you can set how strongly text is followed, or fix the seed, keep it the same between requests **(advice)**. In our test, reading the words once and reusing that reading made clips more alike than sending the words again: 71 against 58 **(hint)**.

## A real example

The mountain temple, from the test. This world came out best with the clip, so expect less from others.

```text
2. genre: meditative folk; instruments: bamboo flute, plucked zither and hand drum;
   mood: patient and clear; mix: open air, light natural echo; tempo: 76 bpm; key: G major pentatonic
3. Notes (beat, length, pitch): 0, 1.5, D5 | 1.5, 0.5, E5 | 2, 2, G5 | 4, 1, E5 | 5, 1, D5 | 6, 2, B4
```

With the clip and notes, all six clips carried the tune, and the sound scored 101, as alike as two halves of one clip. But only one of six passed our tempo check, which is unreliable for slow music: read from the tune itself, four of six were on time. With the facts in words, none carried the tune and the sound scored 52.

The weakest world was the desert highway. There the clip and notes scored 41 on sound, no better than words (43), though the tune was in all six clips.

## What the test could and couldn't tell

| Question | What we saw | How sure |
|---|---|---|
| Notes against note names in words, for the tune | 90% of clips against 1% | Tested, clear, all six worlds |
| Approved clip against written guides, for the sound | 82 against 58 out of 100 | Tested, clear, though two of six worlds showed almost no gap |
| Is it the clip, or just holding the request still? | Clip 82, words read once and held 71 | Tested, only probable: three worlds went the other way |
| Labelled fields against one sentence with the same facts | 56 against 60 | Tested, can't tell |
| Do notes harm the sound? | 7 points less alike on average | Hint, probable |
| Does any guide keep the scene's mood? | One sentence 83, all full guides 46 to 62 | Hint |

## What we don't know

- Sameness scores: 0 is as alike as clips from different worlds, 100 as alike as two halves of one clip. A set can go slightly over 100.
- One small model. Bigger ones may follow words better, and most popular tools work differently.
- Software did the scoring. It can tell that two clips are alike, not that they are good.
- 12-second clips, no singing, no whole songs.
- The advice on mood is untested. It is the next thing to try.
