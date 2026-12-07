# 🟩 Project: NVIDIA on my 2027 GitHub graph

> Draw the NVIDIA logo + wordmark across my contribution graph for the whole of 2027,
> using **only real commits** from my daily learning. Six variants designed and compared;
> **Badge** is the one I'm building. Starts 1 Jan 2027.

<img src="art/nvidia-2027.png" alt="NVIDIA drawn across the 2027 GitHub contribution graph" style="width:100%; border-radius:8px; margin:4mm 0">

## 1. The key idea: the real logo is negative space

The NVIDIA mark is **a green square with the eye cut out of it in white** — the eye is a hole,
not a drawing. A contribution graph works exactly the same way: a block of art days is the green
square, and the days I leave at 1 commit inside it are the white eye. So the graph can render
the real logo almost literally. Line art can only ever be an impression of it.

That's the difference between variant 1 (my original) and variant 2 (the one I'm building).

## 2. The six variants

<img src="art/nvidia-2027-variants.png" alt="Six variants of the NVIDIA contribution-graph design compared" style="width:100%; border-radius:8px; margin:4mm 0">

| Variant | Art days | Background days | Verdict |
|---|---|---|---|
| Outline | 100 | 265 | ✅ |
| Badge  (recommended) | 128 | 237 | ✅ |
| Badge (light) | 122 | 243 | ✅ |
| Inverted badge | 99 | 266 | ✅ |
| Knockout | 157 | 208 | ❌ unreadable |
| Negative | 266 | 99 | ❌ unreadable |

### 1 · Outline

**100 art days · 265 background days**

Line-art swirl + outline letters. The original design.

```
 ......####..........................................
 .....#....##...#...#.#...#.###.####..###..###.......
 ....#..###..#..##..#.#...#..#..#...#..#..#...#......
 ....#.#...#.#..#.#.#.#...#..#..#...#..#..#####......
 ....#.#####.#..#..##..#.#...#..#...#..#..#...#......
.....#.......#..#...#...#...###.####..###.#...#......
......#######....................................... 
```

### 2 · Badge  (recommended)

**128 art days · 237 background days**

The real logo: solid green square, eye carved out as empty days.

```
 ..#############.....................................
 ..###.......###..#...#.#...#.###.####..###..###.....
 ..#...#####...#..##..#.#...#..#..#...#..#..#...#....
 ..#..###.###..#..#.#.#.#...#..#..#...#..#..#####....
 ..#...##.####.#..#..##..#.#...#..#...#..#..#...#....
...###........##..#...#...#...###.####..###.#...#....
...#############.................................... 
```

This is the build. The badge is 13×7 — a green square with the eye, its pupil and the swoosh
carved out as 1-commit days. Costs 28 more heavy days than the outline, and buys an actual logo.

### 3 · Badge (light)

**122 art days · 243 background days**

Same idea, 11-wide badge. 23 fewer heavy days.

```
 ...###########......................................
 ...###.....###..#...#.#...#.###.####..###..###......
 ...#..#####..#..##..#.#...#..#..#...#..#..#...#.....
 ...#.###..##.#..#.#.#.#...#..#..#...#..#..#####.....
 ...#..##.###.#..#..##..#.#...#..#...#..#..#...#.....
....###......##..#...#...#...###.####..###.#...#.....
....###########..................................... 
```

### 4 · Inverted badge

**99 art days · 266 background days**

Badge flipped: the eye is green, the square is empty.

```
 ....................................................
 .....#######.....#...#.#...#.###.####..###..###.....
 ...###.....###...##..#.#...#..#..#...#..#..#...#....
 ...##...#...##...#.#.#.#...#..#..#...#..#..#####....
 ...###..#....#...#..##..#.#...#..#...#..#..#...#....
......########....#...#...#...###.####..###.#...#....
.................................................... 
```

Genuinely nice, and the **cheapest of all four working variants**. But it's the logo in reverse —
green eye on an empty square, where the real mark is a white eye on a green square. Keeping it
as the fallback if 128 art days turns out to be too much.

## 3. What didn't work, and why

### 5 · Knockout

**157 art days · 208 background days**  ·  ❌ does not work

Letters carved out of a solid bar.

```
 ..#############.....................................
 ..###.......###.#.###.#.###.#...#....##...##...##...
 ..#...#####...#.#..##.#.###.##.##.###.##.##.###.#...
 ..#..###.###..#.#.#.#.#.###.##.##.###.##.##.....#...
 ..#...##.####.#.#.##..##.#.###.##.###.##.##.###.#...
...###........##.#.###.###.###...#....##...#.###.#...
...#############.................................... 
```

### 6 · Negative

**266 art days · 99 background days**  ·  ❌ does not work

Whole year green; logo and letters are the empty days.

```
 ####################################################
 #####.......#####.###.#.###.#...#....##...##...#####
 ###...#####...###..##.#.###.##.##.###.##.##.###.####
 ###..###.###..###.#.#.#.###.##.##.###.##.##.....####
 ###...##.####.###.##..##.#.###.##.###.##.##.###.####
######........####.###.###.###...#....##...#.###.####
#################################################### 
```

Both fail for the same reason: **a letter carved out of a solid field needs a stroke at least
2 cells thick to read, and I only have 5 rows for letter height.** At 1-cell strokes the gaps
close up visually and `NVIDIA` turns into a texture. Negative space works for the logo because
the eye is a big simple shape; it does not work for small type.

There's also a hard ceiling I ran into: **the logo square can only ever be 7 cells tall.**
Making it wider doesn't add detail, it just stretches the eye sideways. 21-wide and 19-wide
badges both read worse than the 13-wide one. 13×7 is about the limit.

## 4. The plan — how many commits per day, all 365 days

| Day type | Commits that day | How many days |
|---|---|---|
| **Background** | **1** | 237 |
| **Art** | **8 or more** | 128 |

Total for the year: about **1,261 commits**.

GitHub's shades are **relative to my own busiest days**, not fixed numbers. With most days at 1
and art days at 8, the art days land in the top band and everything else in the lowest. The gap
matters more than the exact numbers; **8 is the floor, not a target**, and going higher is safe.

### What the 8 commits on an art day actually are
Not 8 programs. My daily cap is still **1 LeetCode + 1 HackerRank commit**. An art day is a
normal study day, committed in pieces instead of one lump:

1. LeetCode solution
2. HackerRank solution
3. `approaches.md` — the other ways to solve them
4. `mistakes-journal.md` — what I got stuck on
5. The day's lesson file or exercise script
6. `notes.md` / cheat sheet updates
7. `progress.md` — hours and status
8. Rebuilt PDFs, or a second commit on any of the above

All real work I already do. If a day genuinely can't carry 8 commits, **drop that pixel and
accept the gap** — faking commits is not on the table.

### Month by month

| Month | Days | Art days | Background days | Dates that need 8+ commits |
|---|---|---|---|---|
| January | 31 | 12 | 19 | 17, 18, 19, 20, 21, 22, 23, 24, 25, 29, 30, 31 |
| February | 28 | 17 | 11 | 1, 5, 6, 7, 10, 13, 14, 16, 17, 18, 20, 21, 23, 24, 25, 27, 28 |
| March | 31 | 18 | 13 | 2, 6, 7, 9, 10, 11, 13, 14, 16, 17, 18, 20, 21, 24, 25, 27, 28, 29 |
| April | 30 | 13 | 17 | 1, 3, 4, 5, 9, 10, 11, 12, 13, 14, 15, 16, 17 |
| May | 31 | 9 | 22 | 3, 4, 5, 6, 7, 11, 19, 27, 31 |
| June | 30 | 8 | 22 | 1, 2, 3, 4, 14, 15, 16, 24 |
| July | 31 | 7 | 24 | 2, 8, 12, 13, 14, 26, 30 |
| August | 31 | 13 | 18 | 2, 3, 4, 5, 6, 9, 13, 23, 24, 25, 26, 27, 30 |
| September | 30 | 8 | 22 | 3, 6, 10, 13, 17, 21, 22, 23 |
| October | 31 | 9 | 22 | 4, 8, 11, 12, 13, 14, 15, 18, 22 |
| November | 30 | 11 | 19 | 2, 3, 4, 5, 8, 10, 15, 17, 22, 24, 30 |
| December | 31 | 3 | 28 | 1, 2, 3 |

The badge now sits in **Jan–Apr**, so unlike the outline design there's no free ramp-up month —
January opens with the heaviest block of the year. Worth knowing before 1 January.

### The files
| File | What's in it |
|---|---|
| `art/commit-plan-2027.csv` | The plan: every one of the 365 days — `date, weekday, pixel, commits` |
| `art/commit-plan-2027-1-outline.csv` | Same, for variant 1 |
| `art/commit-plan-2027-3-badge-light.csv` | Same, for variant 3 |
| `art/commit-plan-2027-4-inverted.csv` | Same, for variant 4 |
| `art/nvidia-2027.png` | The chosen design |
| `art/nvidia-2027-variants.png` | All six, compared |

## 5. Why the corners are empty

2027 starts on a **Friday**, so week-strip 0 holds only two real days (Fri 1 and Sat 2 Jan).
31 December 2027 is a **Friday**, so the last strip has no Saturday. Those three blanks are
holes in the calendar, not design choices — nothing can be drawn there.

## 6. Rules

- ✅ Every commit is **real work done on that day**. No fake commits, no back-dating.
- ✅ Commit email must be my GitHub account email, or it won't count.
- ✅ Commit to the **default branch** (`main`). Commits on other branches don't count until merged.
- ⚠️ **Never skip a day.** A missing background day is a white hole in the green.
- ⚠️ Keep background days at **1 commit**. A stray 8-commit day adds a pixel that isn't in the design.
- ⚠️ The eye of the logo is made of **background days**. Those days must stay at 1 commit or the eye closes up.
- ⚠️ The graph uses my timezone as GitHub sees it — commit before midnight IST.

## 7. Still to build: `art_planner.py`

A real Python project I write myself, once lists, functions, files and `datetime` are solid:

1. Store the design as a list of strings (Day 05: lists).
2. Loop over every date of 2027 with the `datetime` module.
3. Work out each date's row (weekday) and column (week number).
4. Print the plan, and **today's target** every time I run it.
5. Check my output against `art/commit-plan-2027.csv`.

## 8. Status

- [x] Draft design (2026-10-14)
- [x] Polished outline logo — open-swirl eye (2026-12-06)
- [x] Six variants designed and compared; accurate negative-space badge chosen (2026-12-06)
- [x] Images, per-variant 365-day commit plans (2026-12-06)
- [ ] Write `art_planner.py`
- [ ] Start on 1 Jan 2027 🚀
