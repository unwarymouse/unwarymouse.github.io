<img src="logo.png" alt="ZALiA in Godot logo" width="128">

# ZALiA in Godot

**ZALiA** (*Zelda Again: Link is Adventuresome*) is a fan game made by
[HoverBat](https://github.com/HoverBat1), based on *Zelda II: The
Adventure of Link*. This is just a port of HoverBat's game to the Godot
4.7 engine for Windows, with some minor changes. It aims to play exactly
like the original, and adds a Hard mode, a mods folder and a built-in
editor.

This is an unofficial fan project. It has no connection to Nintendo, and
it is not made by HoverBat or the ZALiA team.

**This is still a beta.** I have yet to beat Hard mode myself, so expect
some bugs and rough edges.

[Get it on GitHub](https://github.com/unwarymouse/zalia-godot)

![The title screen: a sword stuck in a cliff by the sea](title.png)

## What is ZALiA?

ZALiA takes *Zelda II* from 1987 and builds on it. Its gameplay is a
direct translation of the original's assembly code, so Link walks, jumps
and fights the way he did on the NES. HoverBat added a widescreen
picture, extra content and many small comforts, a randomizer, skins and
several sets of music and sounds.

It was made in GameMaker: Studio 1.4. If you want the original
game, get it [from HoverBat](https://hoverbat.itch.io/ziiaol); its code
is [on GitHub](https://github.com/ZA-LiA/ZALiA).

## What is the Godot port?

HoverBat's game, rebuilt in the free Godot engine, with some minor
changes. It keeps the original's speeds, hitboxes, enemies and random
numbers. Even seeds of the original's randomizer build the same world
here. On Normal difficulty the game stays like the original; everything
the port adds is optional.

## Highlights

- **The whole adventure.** Overworld, towns, caves, all palaces, every
  boss, the ending and the second quest: 793 rooms.
- **The randomizer.** Shuffles items, spells, enemies, palaces, bosses,
  towns, scenes, costs and colours, with hints.
- **Skins and sounds.** 44 skins for Link and several sets of music and
  sounds.
- **Hard mode.** More and stronger enemies, guards in front of palace
  items, bosses that heal and call helpers, and one life. New in this
  port.
- **Your own adventures.** Each one has its own folder in `mods`, with
  its own rooms, pictures, sounds and saves. New in this port.
- **A built-in editor** for rooms, enemies, doors and the numbers of the
  game. New in this port.
- **Moddable like classic Doom.** Files next to the program take the
  place of the built-in ones. Whatever is missing comes from the
  program.
- **Safer saves.** A damaged file is marked, and the game tells you when
  saving failed.
- **The original's options**, among them the DEV TOOLS page. The port
  adds SELF-HEALING to it, which slowly refills Link's life.

## A quick tour

### Overworld and towns

Walk across Hyrule, visit towns, talk to people and learn spells. The
wide picture shows more of the world than the NES did.

![The overworld near the town of Rauru, with forest, mountains and caves](overworld.png)

![Link in the town of Rauru](town.png)

Whoever meets a monster on the overworld fights it from the side:

![A fight in a field after an encounter on the overworld](field.png)

### Randomizer

Choose what is shuffled when you register a name. The row of small
pictures is the seed: the same seed and settings give the same world.

![The randomizer settings, with items, spells, enemies, dungeons and towns, level costs and the seed](randomizer.png)

### Hard mode

Set DIFFICULTY to HARD when you register a name, with or without the
randomizer. A game over comes after one death, and kills give half the
experience.

![The register page with the difficulty set to Hard and a list of what it changes](difficulty.png)

Palaces and caves hold more enemies than usual, and some have learned
something new, such as a Stalfos that shoots.

![Link between two Iron Knuckles in the fifth palace, with a third on the way](hard-knights.png)

![A cave full of bats](hard-cave.png)

![Link jumps between three Wizards in the sixth palace](hard-palace.png)

In palaces 1 to 5 a boss guards the item. The way to it stays shut until
you win.

![Gooma swings his flail in front of the locked door to the first palace's item](hard-guard.png)

### Hard mode boss fights

Bosses heal while they fight and call helpers from their palace, some at
the start and some at half health.

**Horsehead** calls Wosus, then Bots from the ceiling:

![Link fights Horsehead while a Wosu attacks from behind and two Bots fall](hard-horsehead.png)

**Helmethead** brings Bots and a Stalfos, and his own heads still fly
around:

![Helmethead with a flying head, a falling Stalfos and three Bots](hard-helmethead.png)

**Rebonack** has Myus on the floor and Maus in the air:

![Rebonack and his horse with two Myus and two flying Maus](hard-rebonack.png)

**Carock** gets help from Fiery Moas, then from two Wizards:

![Carock and two Wizards cast at Link, who jumps over fire on the floor](hard-carock.png)

**Gooma** fights next to Anerus and Myus:

![Link jumps at Gooma between Anerus and Myus](hard-gooma.png)

**Barba** calls a single Wizard. One push, and Link is in the lava:

![Barba breathes fire at Link while a Wizard casts from the far platform](hard-barba.png)

**Thunderbird** calls a giant Bot that bursts into small ones:

![Thunderbird above Link, with a giant Bot beside the altar](hard-thunderbird.png)

**Shadow Link** fights in several phases. He calls helpers, and earlier
bosses stand in for him:

![Shadow Link and a Fokka attack from both sides](hard-shadow-link.png)

![Barba rises in Shadow Link's room and breathes fire](hard-shadow-barba.png)

### The editor

Paint rooms, place enemies and items, connect doors, and press F5 to
play from where you are.

![The editor with a room of Midoro Palace and the list of entities](editor.png)

You can change the numbers of the game, such as health, damage, spell
costs and the experience for each level. You can also make variants of
enemies: pick a kind, a colour and abilities.

![The Enemy variants page with the Fire Stalfos, who shoots a fireball after his attack](editor-variants.png)

## Getting started

1. Download the zip from the project's
   [Releases](https://github.com/unwarymouse/zalia-godot/releases) page and unpack it
   into a folder of its own.
2. Start `ZALiA.exe`. It is not code-signed, so Windows SmartScreen may
   warn you: choose **More info > Run anyway**.
3. Choose **REGISTER YOUR NAME**, enter a name, set RANDO and DIFFICULTY
   if you like, and finish with **DONE**.

### Controls

| | Keyboard | Controller |
|---|---|---|
| Move | WASD or arrow keys | D-pad |
| Jump | Space | A |
| Attack | Ctrl | X |
| Magic | T | Back |
| Pause | Enter | Start |
| Options | O | both shoulder buttons + Y |
| Fullscreen | F | |
| Sounds, music on or off | N, M | |

The controller's buttons can be changed in the options. The keys cannot,
as in the original.

### Mods and the editor

Start these from a command prompt in the game's folder:

```
ZALiA.exe --edit mymod      open the editor; makes mods\mymod if it is not there
ZALiA.exe --mod mymod       play it
ZALiA.exe --mod example     play the small example that comes with the game
```

A double-click on `ZALiA Editor.bat` opens the editor too, with a list of
your adventures. `MODDING.txt` in the zip explains everything.

## Good to know

- Only Windows has been built and tested.
- Saves are in `%APPDATA%\Godot\app_userdata\zalia-godot`. Each
  adventure in `mods` has saves of its own.
- The editor cannot change the overworld, texts, pictures and sounds
  yet. That works by hand, as the modding guide explains.
- A few rows of the original's developer tools are missing.
- Take adventures only from people you trust. The game has not been
  checked against files made to do harm.

## Credits

- **ZALiA**, the original game, by [HoverBat](https://github.com/HoverBat1) and the people
  who contributed to it, music, sounds and skins included. This product
  includes software developed by HoverBat. ZALiA's licence comes with
  the game.
- **Godot Engine** by its contributors, under the MIT licence.
- *Zelda II: The Adventure of Link* and its characters belong to
  Nintendo.
