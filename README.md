# Red Faction (N-Gage): cheat codes and cheat menu

**Developed by RazvanG** · [github.com/razvang-dev](https://github.com/razvang-dev)

Two cheat codes for the N-Gage version of Red Faction are known on the internet, but they do nothing until you find a secret room. This repository has two things:

- **All six codes,** with a master code that unlocks the others. They work in the untouched retail game.
- **A patch** that adds Cheats to the pause menu: God Mode, Infinite Ammo, a hidden FPS display, and every level. One of them is a version of Medical Research that the game never uses.

![Pause menu with Cheats, the Cheats page, and two weapons in the unused level](docs/preview.png)

*The patched game: pause menu, the Cheats page, and the unused level 6d with All Weapons and Show FPS on.*

**This repository does not contain the game.** For the patch you need your own dump of retail version 1.19.

## Contents

1. [Quick start](#quick-start)
2. [The codes](#the-codes)
3. [The cheat menu](#the-cheat-menu)
4. [Installing the patch](#installing-the-patch)
5. [What was found](#what-was-found)
6. [How the patch works](#how-the-patch-works)
7. [What was tested](#what-was-tested)
8. [Technical reference](#technical-reference)
9. [Credits](#credits)

## Quick start

**Without the patch:** in a level, type **# 5 3 2 6 7 #**. This unlocks all the other codes. Then type for example **# 3 7 4 2 7 #** for all weapons.

**With the patch:**

1. Run `python add_cheat_menu.py DUMP.zip`
2. Load the new zip in the emulator.
3. Pause the game, press **up** to reach **Cheats**, and press **5**.

## The codes

Type them in a level. Start and end with **#**.

| Code | What it does | Shown in the secret room of |
|---|---|---|
| **# 5 3 2 6 7 #** | **Unlocks the five codes below** | nowhere |
| # 8 6 6 4 2 # | 100 armor | Crevasse |
| # 2 4 5 5 9 # | 100 health | Corporate HQ pt.2 |
| # 5 3 7 8 7 # | Full ammo for the weapons you have | Capek's Lair |
| # 3 7 4 2 7 # | All weapons, with full ammo | The Inner Sanctum |
| # 7 6 6 7 6 # | Armor, health and all weapons | Merc Command Center |

- **The five codes are locked.** Each one works only after you find the secret room that shows it. The master code opens all of them at once.
- **You do this only once.** The game remembers which codes are unlocked.
- **All weapons take a moment.** The game loads them from the card. In the emulator it stands still for up to a minute.
- **The codes work in single player only.**

## The cheat menu

Pause the game. **Cheats** is above Sound. Press **up** once, then **5**.

| Entry | What it does |
|---|---|
| God Mode | Your health goes back to 100 all the time |
| Infinite Ammo | The weapon in your hand is always full |
| Show FPS | Frames per second, free memory, and the number of the last key |
| All Weapons | The same as code 37427, and it does not need to be unlocked |
| Health + Armor | 100 health and 100 armor |
| Level | Choose a level with left and right, and press 5 to go there |

**Keys:** up and down to move, left and right to change, **5** to select, **7** to go back. The right soft key closes the menu.

- **God Mode** does not save you if you fall into a pit. Without this exception you would fall forever.
- **Level** keeps your weapons, health and armor. Your saved games are not changed.
- **Level 30** is the unused one, "Medical Research (6d)". After it, the game goes on with level 18.
- **The switches** are off every time the game starts.
- **In multiplayer,** Cheats is not in the menu.

## Installing the patch

You need [Python](https://www.python.org/downloads/) 3.8 or newer and your own dump of retail version 1.19, as a `.zip` or a folder. There is nothing else to install.

1. Open a terminal in the folder with `add_cheat_menu.py` and run:

   ```
   python add_cheat_menu.py DUMP.zip
   ```

   On macOS and Linux the command may be `python3`.

2. You get a new zip next to your dump, with `(Cheat Menu)` in its name. To choose the name yourself, add `-o OUTPUT.zip`.
3. Load the new zip as usual, for example by importing it in [Project ITERUM](https://github.com/razvang-dev/project-iterum).

The script checks the game first and stops if it is another version. Your dump is only read, never changed.

The finished zip contains the full game. If you want to share the mod, share the script instead.

**On a real N-Gage:** not tested.

**To undo the change:** use your original dump again.

## What was found

**Why the known codes can fail.** The program has a lock for each of the five codes. Five secret rooms show a code on the screen and open its lock at the same time. If you read the code somewhere else, the lock is still closed.

**The master code.** The sixth code opens all five locks. No room and no text in the game mentions it.

**An unused version of a level.** The game file contains `level_06d.xff`. Its name says that it was the fourth part of Corporate HQ, but the game has only three. It is another version of level 17, Medical Research: it starts in the same corridor and uses the same parts, but about 40% of its data is different. It has guards, weapons, locked doors with switches, and an exit.

**A level that does not exist.** The last entry in the list of levels is `level_00.xff`. This file is not on the card. The patch gives this place to level 6d.

**An FPS display.** It also shows the free memory and the last key. The game can draw it, but nothing turns it on.

## How the patch works

**The menu.** The pause menu gets one more line, and the new code draws the page with the game's own font.

**All Weapons** calls the function of code 37427. **Show FPS** turns on the display that was already there.

**God Mode and Infinite Ammo are new.** The game has nothing like them. The new code runs in every frame of the player.

**Level** uses the game's own way to go to the next level, but with the number you choose.

**Level 6d** needs only a different file name in the list of levels. Nothing in the game file is changed.

## What was tested

All tests ran in Project ITERUM v0.51.1 for Linux, as an N-Gage QD (RH-29) with firmware V04.10.

**Retail, untouched:**

- # 5 3 2 6 7 # and then # 3 7 4 2 7 # in the first level of a new game: all weapons, with full ammo.
- The other four codes were read from the program, not typed.

**Patched:**

- God Mode in Docking Bay pt.2: 100 health after half a minute under fire. After turning it off, the player died in the same place.
- Infinite Ammo, All Weapons, Health + Armor, and Show FPS.
- Level: going to levels 7, 17, 29 and 30.
- Level 6d: it loads, and the player can walk, open the menu and use all weapons. The way from level 30 to the next one was tested with a special build.

**Not tested:**

- Playing level 6d from start to end
- Every level in the list
- Vehicles with God Mode
- Multiplayer
- Other languages than English
- A real N-Gage or N-Gage QD, and the original N-Gage (NEM-4) in the emulator

## Technical reference

### Files

| `6r09.app` | Size | SHA-256 |
|---|---|---|
| Retail 1.19 | 1,101,908 | `a8dd91e2309ff4462974f7345866cbdbb365c62f35b0c33a9ee3c4f21a65987c` |
| Patched | 1,103,128 | `eb42124633e558f0ebba0c856aaf0b281a34a6cce161ab083488658170d26200` |

### Format of the program

`6r09.app` is an ordinary EPOC E32 program and is not compressed. The code starts at offset `0x7C` in the file and at address `0x10000000`. All addresses below are for that base.

### Changed words

Bytes are in file order.

| Address | Offset | Before | After | Purpose |
|---|---|---|---|---|
| `0x10042734` | `0x0427B0` | `013083e2` | `671203ea` | After level 30, go on with level 18 |
| `0x10045DE4` | `0x045E60` | `b8009ae5` | `fe0303ea` | Pause menu: draw the Cheats page |
| `0x100461B8` | `0x046234` | `1a0100ea` | `f80203ea` | Pause menu: draw the line Cheats |
| `0x100468B4` | `0x046930` | `0330a0e3` | `2d0103ea` | Pause menu: one more line |
| `0x10046714` | `0x046790` | `70309ae5` | `f90103ea` | FPS display: use the switch |
| `0x10046FF0` | `0x04706C` | `20309fe5` | `d7ff02ea` | Pause menu: keys |
| `0x10055B9C` | `0x055C18` | `3c3395e5` | `51c502ea` | Player: God Mode and Infinite Ammo |
| `0x100FB704` | `0x0FB780` | `6c5f3030` | `6c5f3036` | `level_00.xff` becomes `level_06d.xff` |
| `0x100FB708` | `0x0FB784` | `2e786666` | `642e7866` | the same |
| `0x100FB70C` | `0x0FB788` | `00000000` | `66000000` | the same |

### New code

1,220 bytes at `0x10106D70`, right after the original code. The code size, the start of the imports and relocations, and the checksum in the header are adjusted. The ARM source is at the end of the script. The code needs no relocations.

### Functions

| Function | Address |
|---|---|
| Check a code | `0x100468FC` |
| Keys in a level and in the pause menu | `0x10046DA4` |
| Draw the display and the pause menu | `0x10045068` |
| Open or close the pause menu | `0x1004680C` |
| All weapons | `0x10055078` |
| Full ammo | `0x100550FC` |
| Open the lock of a code (`cheat1` to `cheat5`) | `0x1003C0D0` |
| Next level | `0x10042724` |
| Choose a level by number | `0x100496BC` |

### Values in memory

| Value | Object | Offset |
|---|---|---|
| Number of the level, starting with 0 | game | `0x850` |
| The five locks, one byte each, 1 is open | game | `0x44C` to `0x450` |
| Health, 16.16 fixed point | player | `0x33C` |
| Armor, 16.16 fixed point | player | `0x340` |
| Show FPS | display | `0x70` |

The locks are saved in `C:\System\Apps\6R09\config.bin`.

## Credits

**RazvanG**: research, development, game dumps and Project ITERUM · [github.com/razvang-dev](https://github.com/razvang-dev)

All testing was done in Project ITERUM.

This is an unofficial, non-commercial fan project. Red Faction, THQ, N-Gage and all original game content belong to their respective owners.
