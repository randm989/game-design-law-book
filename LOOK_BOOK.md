# The Look Book: a style guide that keeps AI-made characters and style the same

**Credit:** the idea for this guide came from Josh Rutz ([joshrutz.com](https://joshrutz.com)). Josh asked how to write a style guide that keeps AI-made assets coherent. That means the character, the look, and the things a still can't show, such as movement, effects and light. Claude ran the test and wrote this up. If you use or adapt it, please credit Josh Rutz and link to joshrutz.com.

**What backs it:** 108 test pictures and 39 test clips, made with Kling's image and video models and marked by AI judges who didn't know which guide made what. The character sheet result is a strong sign for these tools. Most of the rest is weaker, and marked so. What we tested and what we didn't is in the table near the end.

Lines marked **(tested)** come from the planned test. **(hint)** means we noticed it in the results afterwards. **(advice)** means our judgement or common practice, not tested. The parts were tested one by one, not all together.

## The idea

Put each rule where the model can hold on to it.

| What must stay the same | Where the rule goes | Why |
|---|---|---|
| Who the character is | **A character sheet**, sent as a picture with every request | Words alone let small things drift: 49 out of 100 for keeping the character, against 72 for guides with a sheet **(tested)** |
| Details that must be right | **The sheet and the words, saying the same thing** | Where our sheet was wrong, the picture usually beat the words **(hint)** |
| Medium, colour, light | **Words**, copied without changes | With every full guide, the pictures matched each other on look and light at 94 or more out of 100, against 75 and 67 for one sentence **(tested)**. A second picture for the look matched as well. We prefer words because they kept more of the light we asked for: 53 out of 100 with sheet plus words (78 with the form), and 3 with a second picture. They also kept more of the colours: 56 against 19 **(hint)** |
| How things move, how smoke and sparks behave | **Numbers and counts**, in the video prompt | "6 to 10 solid orange cubes that fall straight down" held better than "toy-like sparks" **(hint)** |
| Exact frame timing, such as animating on twos | **The edit**, after the clip is made | Asking gave it in 3 of 6 clips, not asking in 1 of 3, the edit in 3 of 3 **(tested)** |

## Template (copy from here)

Fill in the square brackets, and leave the brackets out. Keep one Look Book per character and world.

```text
LOOK BOOK: [character name], [project]

1. CHARACTER SHEET: [file name of the picture]. Checked against part 2 on [date].

2. CHARACTER: [Name] is [who or what, in a few words].
   [6 to 8 facts you could check by looking. Use counts, colours, sides and shapes:]
   - [head and face]
   - [hair, ears or hat, with the way it points]
   - [main clothing, with colour and how many buttons, stripes, pockets]
   - [what is carried, on which side]
   - [feet]
   - [body shape, as "N heads tall"]

3. LOOK: [medium]. [line or surface]. [texture, or "no texture"].
   Palette of [5 to 8 colours], with [special colour] only for [the one thing].

4. LIGHT: [hard or soft] light from [direction], [warm, cold or neutral], [what the shadows look like].
   In clips: [what the light does over time, such as "never flickers or moves"].

5. EFFECTS (use only in shots that have them)
   For pictures: [smoke / sparks / water] is [what it is made of or drawn as], never [what it must not look like].
   For clips: [how many pieces], [shape], [colour], [how they appear], [how they leave], [what they never do].

6. MOVEMENT (video only)
   [what moves first, and what follows, by how much]
   [how long one move takes]
   [what happens at a stop: dead still for N seconds, or N smaller swings]
   [what never happens]

7. IN THE EDIT: [on twos, on threes, or nothing]. [Anything else added after the clip is made.]

8. MAY CHANGE: pose, expression, camera, place, time of day, weather. Nothing else.
```

## How to write one

1. **Write the facts first, as things you can count or point at.** "Two big yellow buttons", not "charming buttons" **(advice; all our full guides did this, so we can't say how much it helps)**.
2. **Make two or three character sheets and check each one against the list, fact by fact.** This is the step to be strict about. Our sheets each got at least two facts wrong, and the wrong sheet facts were copied into scene after scene even though the words said otherwise **(hint)**.
3. **Fix the disagreement, whichever way.** Make the sheet again, or change the words to match a sheet you like. Never leave the two at odds **(advice)**.
4. **Send the sheet and the words with every single request.** A second try or a new scene is a new request **(tested against sending no sheet)**.
5. **Leave EFFECTS out of any shot that has none (advice).** In our test the line about how smoke should look went into every request. Smoke or sparks then turned up in most scenes that had asked for none **(hint)**.
6. **Describe movement in numbers.** Say what moves first, how long a move takes and what a stop looks like. On average, naming a style ("tight, mechanical") did little more than saying nothing. This was clearest for our robot. Results depend on the video model: the same numbers scored 83 out of 100 on one and 56 on another, for the same actions **(hint)**.
7. **Check that the action still happens.** Strict movement rules can cost some of it: the asked action scored 83 out of 100 with numbers and 94 with labels **(hint, too close to call)**.
8. **Do frame timing in the edit.** The command is below **(tested)**.
9. **Check every new picture against part 2**, and against the sheet, before you use it **(advice)**.

## Prompts to use with it

Replace "image 1" with whatever your tool calls the first attached picture. In Kling it is `图片1`.

**Make the character sheet** (used in our test)
> Character sheet of [Name], [who or what]: the same character four times on a plain pale background: a large close view of the head, then the whole body from the front, from the side and from the back.
> Medium: [part 3]
> Character: [the facts from part 2]
> Neutral pose. No captions or labels.

**Check the sheet** (any chat model that can see pictures; close to what our judges were asked)
> Here is a character sheet and a list of facts. For each fact, look closely and answer yes, no, or can't tell. Count when a fact gives a number. Say where the views contradict each other. [paste part 2]

**Make a picture** (used in our test; attach the sheet. We always sent the Effects sentence. We now suggest it only where the scene has an effect.)
> Use image 1 as the character sheet for [Name]. Keep the same character. Take nothing else from it: not the pose, the background or the layout.
> [Name] is [who or what]. Character: [the facts from part 2]
> Style: [part 3] [Part 4, first line] Effects: [part 5, for pictures]
> Scene: [Name], [what happens, where, seen from where].
> One single full-frame picture, 16:9. No captions or labels, no borders, no panels.

**Make a clip** (used in our test; attach a picture made with the prompt above as the first frame. Leave out part 5 if the shot has no effect.)
> One continuous [4]-second shot with no cuts. The camera does not move. [Name] [does one thing].
> MOTION: [part 6]
> EFFECTS AND LIGHT: [part 5, for clips] [part 4, in clips]
> Exclude: captions, logos, split screen, borders, music, dialogue.

**The first frame of a clip.** Use the picture prompt with a scene like this, so the action isn't half over when the clip starts. The scene wording is adapted from our test, where the two-picture guide made these frames.
> [Name], whole body in view, three-quarter view, both arms and the chest visible, in a wide simple place with room to move. [Name] is about to [do the action], and has not started. No smoke, dust or sparks yet.

**Put a finished clip on twos** (tested; needs the free tool ffmpeg and a 24-frames-a-second clip)
```text
ffmpeg -i clip.mp4 -vf "fps=12:round=down,fps=24" -c:v libx264 -crf 14 clip_on_twos.mp4
```
For threes use `fps=8` in place of `fps=12` **(advice)**.

**For a film with several shots**, use this with the [Shot Sheet](SHOT_SHEET.md). Parts 3 and 4 become its STYLE line, and part 2 its CHARACTER line. The character sheet helps you make each block's first picture **(advice; the two guides were not tested together)**.

## Movement words, turned into numbers

These are the ones we tested. On average the left side did little on its own, most clearly for the robot. For the marionette's movement, the label did as well as the numbers **(hint)**. The second table is for effects and light, which we always sent together.

| The label | The same idea in numbers |
|---|---|
| Loose marionette motion | Each string pulls first and the limb follows a quarter of a second later. The feet skim the floor and never push off. After every stop, the arms and legs swing 2 more times, smaller each time, before they hang still. |
| Animated on twos, snappy | 12 drawings a second: every drawing is held for exactly 2 frames of 24, and nothing moves in between. Before and after each big move the pose is held completely still for half a second. Each change of pose takes no more than 4 drawings. (For the 2-frame timing itself, use the edit.) |
| Tight, mechanical | Only one part moves at a time. Each move lasts a quarter of a second, starts at full speed and stops dead, with no easing and no overshoot. Then everything is completely still for a quarter of a second before the next part moves. |

| The label | The same idea in numbers |
|---|---|
| Handmade cotton-wool dust. Theatre spotlight. | Dust is 3 to 5 separate cotton-wool puffs on wires. They keep their shape, and leave by being pulled up out of the picture, never by fading. The spotlight stays fixed at the upper left and never flickers or moves. |
| Cartoon smoke puffs. Flat cel shading. | Smoke is 3 flat cream shapes with an ink outline. They pop on, shrink over 4 drawings and pop off, with no blur and no see-through. Shading stays two flat tones with a hard edge in every frame. |
| Toy-like sparks. Cold light with a cyan lamp. | Sparks are 6 to 10 small solid orange cubes. They fall straight down and vanish after half a second, with no glow and no trails. The cyan chest lamp stays at the same brightness in every frame. |

Other movement styles you may want to spell out this way, not tested: weightless, heavy, underwater, puppet on a rod, limited animation on threes.

## A real example

Put together from our test, for a robot in a toy-like 3D style. This is the wording we sent, *before* the fix in step 3, so three facts clash with the sheet. The note below says which. (It is also taller than wide on the sheet, which our judges let pass.) Part 8 is a note to yourself; no prompt above uses it. The number 7, the stripes and the chest lamp stayed on in all six pictures.

```text
1. CHARACTER SHEET: robot_sheet. Three facts below don't match it.
2. CHARACTER: Bolt is a squat repair robot in a chunky toy-like 3D style.
   - cube-shaped head with one round green eye, off-centre to the right
   - one bent antenna with a red ball on top
   - barrel-shaped body in chipped white paint
   - a black number 7 on the chest, above a round cyan lamp
   - two arms that differ: a claw on the left, a wrench on the right
   - a single wide caterpillar track, no legs
   - 3 orange stripes on the left shoulder
   - body as wide as it is tall
3. LOOK: 3D render of a chunky painted-metal toy, matte plastic and metal; every edge is thick and rounded; matte surfaces with chipped paint, never glossy or mirror-like; palette of white, black, orange, dark grey and cyan, with green only for the eye and red only for the antenna ball.
4. LIGHT: Cold white light from the right, with hard-edged shadows and no coloured light except small lamps on machines.
   In clips: the cyan chest lamp stays at the same brightness in every frame.
5. EFFECTS: For pictures: sparks and smoke are small solid cubes, never glowing streaks or haze.
   For clips: sparks are 6 to 10 small solid orange cubes. They fall straight down and vanish after half a second, with no glow and no trails.
6. MOVEMENT: Only one part moves at a time. Each move lasts a quarter of a second, starts at full speed and stops dead, with no easing and no overshoot. Then everything is completely still for a quarter of a second before the next part moves.
7. IN THE EDIT: nothing.
8. MAY CHANGE: pose, expression, camera, place, time of day, weather. Nothing else.
```

Its sheet drew the antenna straight, the body as a box and, from the front, two claws. By our eye the antenna came out straight in all six pictures (our two judges disagreed on that). None had a barrel body, and at least two had two claws. Yet every prompt said "bent", "barrel-shaped" and "a wrench on the right". That is what steps 2 and 3 are for.

## What the test could and couldn't tell

| Habit | What we saw | How sure |
|---|---|---|
| Send a character sheet with every request | Same character: 72 out of 100, against 49 for words only and 11 for one sentence. In new poses and views the gain was smaller: 7 of 24 exact matches against 0 of 24, and none for our fox | Tested, clear over all scenes. The split is a hint |
| Sheet plus words, or two pictures and few words? | Equal on staying the same (90 and 90). Sheet plus words kept more of the written facts (68 against 52; the form kept 74, but held the character less well). Two pictures showed the asked scene slightly better (99 and 92). | A tie. We picked sheet plus words for the facts, so this is a provisional pick |
| Write the facts as a form (JSON) or as a numbered checklist? | No difference (81 and 81) | Tested, can't tell |
| Movement in numbers, not labels | Movement rules 75 against 56 | Tested, can't tell. All rules together, 81 against 55, is a hint, and most of that gap is the robot |
| Give the video model a sample clip to copy the movement from | 71 against 63 for numbers alone. By our eye it also copied some of the sample's action | Tested, can't tell |
| On twos in the edit | Three clips of three. By asking: 3 of 6. Without asking: 1 of 3 | Tested, but expected by design |

A new character (a felt tortoise) got 86 with sheet plus words, 83 with the form and 69 with one sentence. That is one character, and the first two are close.

## Where it still slipped

- **"The same" is not "identical".** With a sheet, 20 of 36 pictures still had a small difference, such as an extra scarf end or an added pocket. None was judged a different character.
- **Wrong details spread (hint).** Our puppet's sheet had too many scarf stripes and eight or more rivets where the words said three and four. No picture made with that sheet got either count right.
- **Close views came out too wide.** The judges marked them down in 9 of 15 pictures, across all the guides.
- **Seen from behind, the character sometimes faced the viewer anyway.** With sheet plus words this happened to the robot, and the puppet's front armour was drawn on its back.
- **Light over time sometimes slips.** Our second video model changed it abruptly in two puppet clips that said the light never changes, and the robot's lamp brightened in another.

## What we don't know

- One image model (Kling Image 4.0) and two video models (Kling 4.5 Preview, Kling 4.0 Flash). Other tools may differ.
- Four invented characters, none of them human, one per picture. People, groups and speech are not tested.
- The judges were AI (Claude), and so was the author of every guide.
- We did not test the whole Look Book at once, or on a finished film.
- Training a model on your character is another way. We did not try it.
