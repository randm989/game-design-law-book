# <GAME TITLE>: design document

**House rules**
- This document is organised by dependency. Each fact has one home; elsewhere, refer to it by ID.
- When a law changes, follow its "holds up" list, then the lists of the laws there.
- A new system gets new laws with IDs, and both ends of every link.
- Undecided things belong in Open, not in the laws.
- Trace consequences: after any change, find everything that depends on it and correct that too.
- Check limits: before adding or changing anything, check it against all of the game's limits.

## 1. The game in three sentences

<Who you are and where. What you do over and over. How it should feel.>

## 2. The laws

### S: Story and feel

**S1.** <One decision, in one or two sentences, and the reason if there is one.>
**leans on** none | **holds up** S2

**S2.** Limit: <something that must never happen>, because <why>.
**leans on** S1 | **holds up** none

### T: Time

**T1.** <One number you chose, with its unit.>
**leans on** none | **holds up** D1

### M: Money

**M1.** <One number you chose, with its unit.>
**leans on** none | **holds up** D1

## 3. Derived laws

**D1.** <What it is> = T1 x M1 = <the numbers> = <answer, with its unit>.
**leans on** T1, M1 | **holds up** none

## 4. Open

**O1.** <What is not decided yet.>
**would touch** S1, T1
