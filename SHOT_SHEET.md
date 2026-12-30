# The Shot Sheet: a template for AI videos whose shots belong together

**Credit:** the idea for this guide came from Josh Rutz ([joshrutz.com](https://joshrutz.com)), who made a snowboarding film with an AI video tool, needed eight drafts, and asked what matters most for keeping shots coherent. Claude ran the test and wrote this up. If you use or adapt it, please credit Josh Rutz and link to joshrutz.com.

**What backs it:** a test with 20 short films, all from one AI video model. [See the films side by side](https://joshrutz.com/experiments/ai-film-shots.html). We compared five habits people use to keep shots coherent. In films made as separate clips, 21 of 30 cuts showed a slip in the person, the look or the action, most of them small. In films where one prompt asked for all the shots, 2 of 30 did. (A slip: at least two of three judges saw the same kind of fault, even a small one. We chose this simple count after seeing the results; the scores we planned in advance agree.) Counting only cuts where the action repeated, skipped or made no sense, it was 11 against 1. No other habit clearly raised the overall score. One model, 16-second films, AI judges: a strong sign for this kind of film, not a law.

Lines marked **(advice)** are our judgement or common practice. We did not test them.

## The idea

Shots made together match far better than shots made apart. The likely reason: a video model can see what it is drawing right now, but not the clip you made five minutes ago. So plan the film in blocks, not in shots.

- **A block** is one generation: several shots, all written in one prompt. Our blocks were 16 seconds with four shots.
- **A shot** is one distinct thing that happens, seen from one camera position.
- **A cut** is where viewers can get lost. Inside a block, the model joins the shots. Between blocks, you have to.

The key habit, tested: **put every cut that matters inside a block.** Then put the breaks between blocks where the story jumps anyway: a new place, a new time, a new person **(advice)**. The same hero in two blocks needs extra care: see step 4 below.

If the film must match an exact picture in your head, start with "Plan it in a toy model first" further down.

## Template (copy from here)

Fill in the square brackets, and leave the brackets out. Paste each block into your video tool as one prompt, and set the tool's own length to match (16 seconds here). If your tool stops sooner, use fewer shots. We tested four shots of four seconds. STYLE goes into every block word for word. So does CHARACTER, as long as it is the same person; only what they carry may change between blocks. PLACE changes when the story moves.

```text
[16]-second film, 16:9, [four] shots of [4] seconds each, joined by hard cuts at [4, 8 and 12] seconds.
STYLE: [medium]. [Three or four things you would see up close: texture, line, colour].
PLACE: [where, time of day, light, weather].
CHARACTER: One [who], [age, hair, build], [carrying what at the start of this block]. The [who] wears [every piece of clothing, with its colour].
Shot 1 (0-4s): [Framing and place]: the [who] [does one thing].
Shot 2 (4-8s): [Framing, with the whole person in view]: the [who] [does the next thing].
Shot 3 (8-12s): [Framing and place]: the [who] [does the next thing].
Shot 4 (12-16s): [Framing and place]: the [who] [finishes].
Exclude: text, captions, logos, split screen, borders, music, dialogue.
```

(In our test the light and the place were part of STYLE. We gave them their own line here so a film can move; that small change is not tested.)

**Block list** (for you, not for the model)

| Block | Where and when | The shots, one main action each | Why the break after it is safe |
|---|---|---|---|
| 1 | [place, time] | [verb, verb, verb, verb] | [new place, or later] |
| 2 | [place, time] | [verb, verb, verb, verb] | [end of film] |

## How to write one

1. **Tell the story in verbs.** "Rides, splashes, lifts the bike, knocks." One main action is one shot. If two shots share an action, it may be done twice **(advice)**.
2. **Group the verbs into blocks.** Anything that must carry on across a cut goes in the same block **(tested)**. If one place needs more shots than a block holds, break where time can jump ahead **(advice)**.
3. **Write STYLE and CHARACTER once.** Copy them, don't retype them **(advice; every film we made did this, so we can't say how much it helps)**.
4. **Same hero in more than one block? Start each block from a picture.** Make one character sheet, then draw each block's first frame from it, using the block's Shot 1 line. Give that picture to your video tool as the first frame (often called image-to-video) and paste the block prompt with it. The picture prompts are below **(advice; this kept the person and look steady across separate clips, and we did not test it across blocks)**.
5. **Keep the person in every shot.** Even a close shot of wheels or feet should show who it is **(advice; every film we made did this)**.
6. **Say where a big event belongs (advice).** If something can only happen once, name the shot it happens in, and say it has not happened yet in the shot before.
7. **Check every cut, not every clip.** Look at the last second before the cut and the first second after it, and ask the four questions below **(advice)**.
8. **Fix, then join.** If a cut inside a block fails, make that block again. Then join the blocks in any video editor and check the joins the same way **(advice)**.

## The four questions for every cut

| Question | What a slip looks like |
|---|---|
| Same person, same clothes, same object? | The coat gets shorter. The cake gains strawberries. |
| Same look? | The paint style, the colours or the light shift. |
| Does the action carry on? | Something is done twice, skipped, or undone. |
| Same direction on the screen? | Travel to the left becomes travel to the right. |

## If you must make shots as separate clips

Some tools make only one shot at a time. Then use what helped in our separate-clip films, and know its limit:

- **Give every clip its own starting picture**, all drawn from the same character sheet: one picture of the character from the front, side and back. Prompts for both are below. In four films made this way the person and the look held at all 12 cuts. In four films without pictures, the person slipped at 8 of 12 cuts and the look at 5 of 12.
- **Pictures did not fix the action.** It slipped at 6 of 12 cuts with pictures and 2 of 12 without. Check each cut for something done twice, skipped or undone.
- **Writing how each clip starts and ends did not fix it either.** The action slipped at 4 of 12 cuts with those lines and 4 of 12 without. Our clips could not see each other, so the lines had little to hold on to.
- **So cut between clips where nothing has to carry on:** a new place, or later **(advice)**.
- **Try starting a clip from the last frame of the one before (advice).**

The counts here come from eight films and were an extra look after the main results, so treat them as a hint.

## Plan it in a toy model first

Use this when you have an exact picture in your head: who stands where, how the camera moves, when things happen. Build the scene from plain boxes and balls in 3D (Blender and three.js both work for this), settle everything there, and use the video tool only for the polish. The idea is Josh Rutz's.

**What backs it:** one four-second scene, one try of each way, made with Kling. "Off" is how far things were from the plan, on average, as a share of the picture's width. A hint, not a law.

| What we gave the video tool | Off the plan | Look |
|---|---|---|
| Exact words only | 12% | Real, or mostly |
| Words and four stills of the toy model | 4% | Still toys |
| Words and the toy film as a guide video | 1% | Still toys, though the prompt said to copy nothing of the look |
| Two stills repainted as real, used as first and last frame | 4% (8% near the end) | Real |

The last row is not a fair race with the others: another Kling model, another three seconds, and no cut.

**The lesson:** the tool kept what we showed it, the good layout and the bad look alike. So show it the layout *and* the look you want.

1. **Build the toy film.** Fix placement, timing and camera there, where changes cost no credits. Look at 16 to 20 frames after each change. Ours exposed eight mistakes before we spent a credit, such as a gardener putting a pumpkin back while facing away from the barrow.
2. **Save the first and last frame of each shot.**
3. **Have an image model repaint them as real.** Do the first one, then attach it when you paint the second, so the person and place match.
4. **Compare the painted pair with the toy pair.** Is the camera's move still there? Ours lost it at this step, and the clip could not bring it back.
5. **Give the pair to the video tool as first and last frame,** with the action and its times in words. Check the timing near the end, where ours slipped.

We did this for one piece of one shot. Whole shots, cuts and longer films are not tested.

**When not to use it:** first and last frames give you separate clips, and separate clips are where the action slips at cuts (see above). If shots that carry on from each other matter more than exact framing, write one prompt for the whole block. If framing matters more, use this and cut where time or place can jump **(advice)**.

**Worth trying next (not tested):** a painted picture for the look and the toy film for the movement, both in one request.

**Build the toy film** (any model that can write and run code; we did not test this prompt)

```text
Build this scene as a rough 3D film in Blender with Python: [scene, shot by shot, with times]. Use only plain boxes, balls and cylinders. Keep every position, time and camera setting as a number in one file, so I can change them. Show me 16 to 20 frames across the film. List anything that looks wrong: people cut off, things passing through each other, an action facing the wrong way, something that jumps sides at a cut.
```

**Repaint a frame as real** (adapted from our test; attach the toy frame)

```text
The attached picture is a rough 3D block model. Repaint it as one frame of a [real live-action film]. Keep the camera, the framing and the position, size and pose of everything exactly as they are. Replace every plain block with the real thing: [each person and object, with its materials]. No smooth, plain or box-shaped surfaces. STYLE: [your style line]. PLACE: [your place line]. CHARACTER: [your character line]. No text, no borders.
```

For the second frame, attach the first painted one too, and add: "The second picture is another frame of the same film, already repainted. The person, clothes, objects, place and light must match it. Take the camera, positions and pose only from the first picture."

**Join the pair** (adapted from our test; give both painted pictures as first and last frame)

```text
One continuous [3]-second shot with no cuts, 16:9. It starts exactly on the first picture and ends exactly on the last picture. STYLE: [your style line]. PLACE: [your place line]. CHARACTER: [your character line]. Camera: [height, angle, how it moves]. Action: the [who] [does this] at [1.5]s, [does that] by [2.8]s. Exclude: text, captions, logos, split screen, borders, music, dialogue.
```

## Prompts to use with it

**Turn an idea into a shot sheet** (any chat model; attach this guide; we did not test this prompt)
> Here is my idea for a short film: [idea]. The attached guide says how to write it. List the story as verbs, group them into blocks of up to 16 seconds with four shots, and write one prompt per block from the template. Use the same STYLE text in every block, and the same CHARACTER text while the person is the same, changing only what they carry. Give each block its own PLACE line. Put breaks between blocks where the place changes or time can jump ahead. Then list any action that is done twice, or needed and missing.

**Make a character sheet** (used in our test, with an image model). If what they carry changes during the film, leave it out of the sheet **(advice)**.
> Character sheet: the same character three times, from the front, the side and the back, full body, plain background. STYLE: [your style line]. CHARACTER: [your character line]. No text, no labels.

**Make a starting picture** (adapted from our test; attach the character sheet)
> One single full-frame film still, 16:9: the first frame of this shot. The character has the same face, hair, build and clothes as in the attached picture, and carries what the CHARACTER line says. STYLE: [your style line]. PLACE: [your place line]. CHARACTER: [your character line]. Shot: [the shot line; for a block, its Shot 1]. Show the moment just before this action begins. No text, no borders, no panels.

**Make one separate clip** (adapted from our test; add its starting picture if you have one)
> One continuous 4-second shot with no cuts, 16:9. It is shot [2] of [4] in a film. STYLE: [your style line]. PLACE: [your place line]. CHARACTER: [your character line]. Shot (0-4s): [the shot line]. Exclude: text, captions, logos, split screen, borders, music, dialogue.

**Check the cuts** (close to what our judges were asked). First make one picture for each cut: take six stills from each side of it and paste them in order into one image.
> Each picture shows one cut: the last 1.5 seconds before it, then the first 1.5 seconds after it. A change of camera angle, distance or background is normal. For each cut, say whether it is the same person with the same object, the same look, whether the action carries on (or is repeated, skipped or contradicted), and whether the screen direction holds. Give a few words of reason for each.

## A real example

This is a block from the test, with nothing added to help it.

```text
16-second film, 16:9, four shots of 4 seconds each, joined by hard cuts at 4, 8 and 12 seconds.
STYLE: Live-action film. Natural light, late golden afternoon, soft focus background, fine film grain. A walled vegetable garden.
CHARACTER: One gardener, an older man with a white moustache, stocky build, pushing a wooden wheelbarrow full of pumpkins. The gardener wears a brown jacket, a checked shirt, dark trousers and brown boots, and nothing in the outfit is bright or unusual.
Shot 1 (0-4s): Wide shot of the garden path: the gardener pushes the wheelbarrow along the path toward a stone.
Shot 2 (4-8s): Low shot from the ground, the wheel large in front and the whole gardener visible above: the wheel bumps over the stone and one pumpkin rolls off.
Shot 3 (8-12s): Medium shot on the path: the gardener picks up the pumpkin and puts it back on the pile.
Shot 4 (12-16s): Wide shot of a wooden shed: the gardener pushes the wheelbarrow up to the shed and tips the pumpkins out.
Exclude: text, captions, logos, split screen, borders, music, dialogue.
```

Made in one go from this prompt, the judges passed all three cuts. The wheel hits the stone, one pumpkin rolls off, the gardener bends for it, puts it back and wheels the load to the shed.

With the same style and character words, but one clip and one prompt for each shot, all three cuts slipped. (These clips had no starting pictures, which was the weaker way to make separate clips.)

- the pumpkin fell off twice;
- it was back on the load without being picked up from the ground, and the gardener's new cap vanished;
- the jacket changed colour, and the barrow swung round to point the other way.

Both films play side by side in the visual report: https://joshrutz.com/experiments/ai-film-shots.html

## What the test could and couldn't tell

| Habit | What we saw | How sure |
|---|---|---|
| Ask for all shots in one go | Cuts with a slip: 2 of 30, against 21 of 30 for separate clips. It won in all six stories. | Tested, clear |
| Start from a picture | Kept the person and the look steadier. No clear gain once the action is counted too. | Tested, clear for person and look together, but only just |
| Name one direction of travel | The direction on screen held better in two of four stories, but our test can't tell this habit from the next one there. | Tested, can't tell |
| Write how each shot starts and ends | No clear difference. | Tested, can't tell |
| Give the hero one standout colour and shape | No clear difference. | Tested, can't tell |

"No clear difference" does not mean useless. The table rests on 16 films (20 for the first row), which can only show large effects. And films made in one go scored so high that other habits had little left to fix.

## Where it still slipped

Even in one go:

- **Something that can only happen once happened twice.** Shot 1 said "a big wave rises"; the model let it land. Shot 2 then had it land again.
- **A small detail drifted.** A woman's loose hair became the bun the prompt asked for, one shot late.
- **An object turned round.** A paddle's blade swapped ends at a cut. The judges noticed and let it pass.
- **Steps went missing.** In three of ten films a planned step never clearly showed: a shoe put back on, a cake lifted off the table, a kayak pulled up the beach. Watch the block against your list of actions, not only the cuts.

Two costs come with it. You can't redo one bad shot without redoing the block. And a block is short: 16 seconds in our test. The price per second was the same either way.

## Tips from Josh's film and from film craft, not tested here

From Josh's eight drafts:

- Ask for wide shots between closeups, so the audience can see progress.
- Prefer fewer cuts and longer shots.
- Speed can drop at a join. Say how fast things move on both sides of it.
- Sound resets at joins too. Lay one soundtrack over the whole film.
- If the style drifts, run one repaint pass over the finished film, not over single shots.

From film craft:

- Match on action: cut in the middle of a movement, so the eye is busy.
- Stay on one side of the action (the 180-degree rule), so left stays left.
- Change the angle clearly at each cut (about 30 degrees or more), or it looks like a jump.
- Give the hero a shape and colour you could spot in silhouette.

## What we don't know

- We tested one video model (Kling 4.5 Preview), at 480p, with one person per film and no speech.
- The judges were AI (Claude), looking at still frames from each cut. People watching the film may forgive more, or less.
- We did not test how to join two blocks, or a film longer than 16 seconds. That is the next question for any film longer than one block.
- The toy-model way rests on one scene and one try of each version.
