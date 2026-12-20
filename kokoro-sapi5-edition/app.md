<img src="logo.png" alt="Kokoro TTS logo" width="128">

# Kokoro TTS for Windows (SAPI 5 edition)

Adds a voice called **Kokoro TTS** to every Windows program that uses
SAPI 5 voices: screen readers such as NVDA, reading programs such as
Balabolka, the Speech control panel and many games. The voice is spoken
by Kokoro-82M, a neural text-to-speech model by hexgrad that runs on
your own computer and needs no internet connection. It is free software
under the GNU GPL v3.

![The Voice tab of Kokoro TTS Voice Settings](voice-tab.png)

## Highlights

- **Works wherever Windows voices work.** Programs list it as
  "Kokoro TTS", in both 64-bit and 32-bit programs.
- **Runs on your PC.** No account, no internet connection and no
  graphics card needed.
- **41 voices included.** 20 American and 8 British English voices, plus
  Spanish, French, Italian, Brazilian Portuguese and Hindi. Nothing more
  to download.
- **Add your own.** Voices made with Kokoro Voice Trainer install
  straight from their zip.
- **Quick start.** A long sentence starts speaking after its first few
  words instead of after the whole sentence is ready.
- **Speed and volume boost.** Up to 2× slower or faster, and up to
  200 % volume with a limiter that keeps loud passages from distorting.
- **Speech text rules** that change what is said, never what a program
  shows:
  - Your own replacements ("NVDA" → "N V D A").
  - Swear words spoken as "bleep".
  - Web links shortened to "link to github dot com".
  - Acronyms, shorthand and units read the way a field says them:
    Common, Computers, Medical, Engineering, Financial or Military.
  - Phone numbers read digit by digit, and year ranges such as
    "1914-1918" read as two years.
  - Roman numerals read as numbers ("World War II" → "World War two",
    "Henry VIII" → "Henry the eighth").
  - Long runs of symbols, repeated letters and keyboard mash cut short
    or skipped.
- **Dark and light.** The settings window follows the Windows app mode
  and High Contrast themes.

## A quick tour

### Voice tab

Choose which of the Kokoro voices speaks, then set its speed, volume
boost and the pause between sentences. **Test voice** plays the selected
voice before you make it the active one. The Quality column shows the
grade hexgrad gives each voice; A is best. The screenshot at the top of
this page shows this tab in dark mode, and this is the light one:

![The Voice tab in light mode](voice-tab-light.png)

### Speech text tab

The rules that change what the voice says. **Speak** below the tabs lets
you hear the result straight away:

![The Speech text tab](speech-text-tab.png)

In light mode:

![The Speech text tab in light mode](speech-text-tab-light.png)

### In other programs

Programs see one voice, **Kokoro TTS**. Choose it in the program's voice
list; in NVDA, pick "Microsoft Speech API version 5" as the synthesizer
first. In the Windows Speech control panel, the **Settings...** button
opens Kokoro TTS Voice Settings.

## The voices

| Language | Female | Male |
|---|---|---|
| English (United States), 20 | Heart, Bella, Nicole, Aoede, Kore, Sarah, Alloy, Nova, Sky, Jessica, River | Fenrir, Michael, Puck, Echo, Eric, Liam, Onyx, Santa, Adam |
| English (United Kingdom), 8 | Emma, Isabella, Alice, Lily | Fable, George, Lewis, Daniel |
| Spanish (Spain), 3 | Dora | Alex, Santa |
| French (France), 1 | Siwis | |
| Italian, 2 | Sara | Nicola |
| Portuguese (Brazil), 3 | Dora | Alex, Santa |
| Hindi, 4 | Alpha, Beta | Omega, Psi |

The English voices are the strongest. Heart (American English, grade A)
is the one Kokoro TTS starts with.

## Benchmark: Kokoro or Piper?

Kokoro TTS has a lighter sister, Piper TTS for Windows (SAPI 5 edition).
This compares what they cost to run, not how good they sound. Dagoth Ur
is the same speaker trained for each engine from the same recordings;
Heart is one of Kokoro's own voices.

| | Piper medium (Dagoth Ur) | Piper high (Dagoth Ur) | Kokoro (Dagoth Ur) | Kokoro (Heart) |
|---|---|---|---|---|
| Wait before a short sentence starts | 37 ms | 174 ms | 308 ms | 209 ms |
| CPU while speaking, share of one core | 4.5 % | 31 % | 38 % | 38 % |
| Memory, voice loaded | 180 MB | 182 MB | 444 MB | 428 MB |
| Highest memory during the test | 333 MB | 398 MB | 963 MB (two models loaded) | 658 MB |
| Speed, times faster than it plays | 54× | 11× | 7× | 7× |
| Model file on disk | 64 MB | 114 MB | 326 MB | 326 MB |

- **Piper medium is by far the lightest.** Choose it for a slower PC, or
  when the quickest response matters most.
- **Kokoro and Piper high are much closer.** Kokoro uses about 20 to 25 %
  more CPU time and about 2.4 times the memory.
- **None of them uses measurable CPU while silent.**

### Wait before speech starts

Milliseconds from the request to the first audio, with Quick start off
(median of 20 requests):

| Text | Piper medium | Piper high | Kokoro (Dagoth Ur) | Kokoro (Heart) |
|---|---|---|---|---|
| One word | 22 | 104 | 210 | 167 |
| 4 words | 37 | 174 | 308 | 209 |
| 11 words | 85 | 407 | 549 | 477 |
| 31 words | 206 | 1010 | 1093 | 1200 |

### What Quick start does

Quick start speaks the first part of a long sentence while the rest is
still being made. Milliseconds to the first audio (median of 10
requests):

| First sentence | Quick start | Kokoro (Dagoth Ur) | Kokoro (Heart) |
|---|---|---|---|
| 11 words, no comma | Off | 532 | 464 |
| | Balanced (default) | 280 | 209 |
| | Fastest | 282 | 209 |
| 26 words, no comma | Off | 875 | 975 |
| | Balanced (default) | 360 | 242 |
| | Fastest | 264 | 194 |
| 31 words, with commas | Off | 1067 | 1164 |
| | Balanced (default) | 291 | 205 |
| | Fastest | 292 | 206 |

With its own quick start on, Piper medium started the 31-word sentence
in 91 ms and Piper high in 428 ms. Piper cuts only at commas and similar
marks, so without one it waits for the whole sentence: 165 ms and 762 ms
for the 26-word sentence.

The trade-off: where a sentence is cut you may hear a small break or a
change of tone. Very short sentences are never cut, and Quick start can
be switched off.

### How it was measured

On 19 December 2026, on an AMD Ryzen 9 9950X3D (16 cores) with 64 GB of
memory and Windows 10 Pro, using the processor only with 4 threads.
Versions: Kokoro TTS 1.1.3 and Piper TTS 1.7.2. The time a screen reader,
Windows speech and the sound device add is not included. A slower
computer will show longer times.

## Getting started

1. Download `KokoroTTS-Setup-1.1.3.exe` (326 MB) and run it. It needs
   64-bit Windows 10 or 11 and about 1 GB of free disk space while
   installing; about 393 MB stays in use.
2. The installer is not code-signed, so Windows may show "Windows
   protected your PC". Click **More info**, then **Run anyway**.
3. On the last page, leave **Open Kokoro TTS Voice Settings** ticked and
   click Finish. Press **Speak** to hear the voice.
4. Choose **Kokoro TTS** in your screen reader or reading program.
5. For another voice, select it on the Voice tab, press **Use selected
   voice**, then OK. More voices to add, such as Dagoth Ur and Deckard
   Cain, are on the [Kokoro voices](../kokorovoices/) page.

## Good to know

- Kokoro cannot change pitch, so a program's pitch setting has no effect.
- Japanese and Chinese, which Kokoro also speaks, are not included.
- The chosen voice applies to every program at once.

## Credits

Kokoro-82M and the misaki pronunciation lexicons are by hexgrad (Apache
License 2.0). Pronunciation of the other languages comes from eSpeak NG
(GPL v3), and the model runs on Microsoft's ONNX Runtime (MIT licence).
