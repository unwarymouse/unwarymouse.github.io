<img src="logo.png" alt="Piper TTS logo" width="128">

# Piper TTS for Windows (SAPI 5 edition)

Adds a voice called **Piper TTS** to every Windows program that uses
SAPI 5 voices: screen readers such as NVDA, reading programs such as
Balabolka, the Speech control panel and many games. The voice is spoken
by Piper, a neural text-to-speech system that runs on your own computer
and needs no internet connection. It is free software under the GNU
GPL v3.

![The Voice tab of Piper TTS Voice Settings](voice-tab.png)

## Highlights

- **Works wherever Windows voices work.** Programs list it as
  "Piper TTS", in both 64-bit and 32-bit programs.
- **Runs on your PC.** No account, no internet connection and nothing
  sent anywhere.
- **About 180 voices in more than 50 languages.** One British English
  voice is included; the rest download from inside the settings window.
  You can also add Piper voices you downloaded or trained yourself, from
  their files or from a zip.
- **Quick to respond.** A screen reader's interruption stops the voice
  at once, and a long sentence starts speaking after its first clause.
- **Speed and volume boost.** Up to 3× slower or faster, and up to
  200 % volume with a limiter that keeps loud passages from distorting.
- **Speech text rules** that change what is said, never what a program
  shows:
  - Your own replacements ("NVDA" → "N V D A").
  - Swear words spoken as "bleep".
  - Web links shortened to "link to github dot com".
  - Acronyms, shorthand and units read the way a field says them:
    Common, Computers, Medical, Engineering, Financial or Military.
  - Roman numerals read as numbers ("Diablo IV" → "Diablo four",
    "Henry VIII" → "Henry the eighth").
  - Long runs of symbols, repeated letters and keyboard mash cut short
    or skipped.
- **Dark and light.** The settings window follows the Windows app mode
  and High Contrast themes.

## A quick tour

### Voice tab

Choose which of your Piper voices speaks, then set its speed and volume
boost. **Test voice** plays the selected voice before you make it the
active one. Voices with several speakers let you pick who speaks. The
screenshot at the top of this page shows this tab.

### Get more voices

**Get more voices...** lists the Piper voice catalogue, starting with
your Windows language. Select a voice to see its quality, size and
licence, then press **Download**:

![The Get more voices window](get-more-voices.png)

**Medium or high quality?** A high-quality voice needs about five times
the processing of a medium one and about 40–80 MB more memory. On a
16-core Ryzen 9 9950X3D, with the same speaker in both qualities, a
short sentence started speaking after about 0.08 s on medium and 0.4 s
on high; the longest sentence after 0.25 s and 1.3 s. For a screen
reader, medium feels more responsive; on a slower PC the gap grows.

### Speech text tab

The rules that change what the voice says. Each one can be switched
off, and **Speak** below the tabs lets you hear the result straight
away:

![The Speech text tab](speech-text-tab.png)

### In other programs

Programs see one voice, **Piper TTS**. Choose it in the program's voice
list; in NVDA, pick "Microsoft Speech API version 5" as the synthesizer
first. In the Windows Speech control panel it looks like this, and the
**Settings...** button there opens Piper TTS Voice Settings:

![Piper TTS chosen in the Windows Speech control panel](speech-control-panel.png)

## Getting started

1. Download `PiperTTS-Setup-1.7.1.exe` and run it. It needs 64-bit
   Windows 10 or 11 and about 100 MB of disk space.
2. The installer is not code-signed, so Windows may show "Windows
   protected your PC". Click **More info**, then **Run anyway**.
3. On the last page, leave **Open Piper TTS Voice Settings** ticked and
   click Finish. Press **Speak** to hear the voice.
4. Choose **Piper TTS** in your screen reader or reading program.
5. For another voice, press **Get more voices...** on the Voice tab.

The installer includes a full Readme, with troubleshooting and the
details of every speech text rule.
