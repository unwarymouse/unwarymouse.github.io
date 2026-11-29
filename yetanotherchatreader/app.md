<img src="logo.png" alt="Yet Another Chat Reader logo" width="128">

# Yet Another Chat Reader

A Windows app that reads your **Twitch** and **YouTube** chat aloud while
you stream. It can use local Piper voices, the voices built into Windows,
or Microsoft Edge's online voices. Each chatter can get their own voice,
and chat can play sound bites, add effects and start background music
from inside a message.

![The Chat tab reading Twitch and YouTube chat](chat-tab.png)

## Highlights

- **Twitch and YouTube at the same time.** Type a channel name and click
  Connect. You don't need to log in or get an API key.
- **Three kinds of voice:**
  - **Piper:** local neural voices that run on your PC.
  - **SAPI5:** the voices built into Windows.
  - **Microsoft Edge:** about 300 online neural voices.
- **A voice per chatter.** Give regulars their own voice, speed and
  volume. Chatters can also pick a voice themselves with `!setvoice`,
  limited to a list you choose.
- **Inline tags:** chatters can add tags to their messages:
  - `*fart*` plays a sound bite.
  - `*radio*` and `*echo*` add effects.
  - `*pan:left*` moves the voice in stereo.
  - `*pause:1.5*` adds a pause.
  - `*music:sneak*` starts background music.
- **Chat filters:**
  - Skips links, spam, repeated words, duplicate messages and emotes.
  - Filters swear words.
  - Has a blocked-word list and lets you replace words with others.
  - Can expand chat slang and numbers ("gg" → "good game", "1,000" →
    "one thousand").
- **Moderation aware.** Messages deleted by a moderator are not read. An
  optional delay gives moderators time to act first.
- **Intro stingers.** Play a sound or a line like *"{nick} has entered the
  chat"* the first time a regular speaks each stream.

## A quick tour

### TTS tab

Pick a voice, type something and press **Test** to hear it. Inline tags
work here too, so you can try them before chat does.

![The TTS tab](tts-tab.png)

### Chat tab

Connect to a Twitch channel, a YouTube channel or both. The
**Connections** button adds or removes each platform, so one you don't
use stays off the screen. Every message
shows in the log as it's read; YouTube lines are marked `[YT]`.
Right-click a chatter to mute them, give them a voice or change how
their name is spoken. **Skip** cuts off the current message, and you can
also set a global hotkey for it.

The **Connections** window, where platforms are added or removed:

![The Connections window](connections.png)

### Chat Settings

Everything about how chat is read lives in **Chat Settings**.

**Filters** decide which messages get read at all:

![Chat filters](settings-filters.png)

**Custom voices** give chatters their own voice, speed and volume:

![Custom voices per chatter](settings-custom-voices.png)

**setVoice Pool** is the list of voices chatters may choose with
`!setvoice`, each under a short name:

![The setVoice pool](settings-voice-pool.png)

**Replace name** controls how a chatter's name is spoken, so
`xX_Sn1per_Xx` is read as "Sniper":

![Name replacements](settings-replace-name.png)

**Soundbites** map a name to an audio file. Several files under one name
play in turn or at random, and aliases give a sound bite extra names:

![Soundbites and aliases](settings-soundbites.png)

**Music** clips play quietly under the speech when a chatter writes
`*music:name*`. You set how loud the music is:

![Background music](settings-music.png)

**Inline Presets** are shortcuts for tag combinations. With the presets
below, `*preset:ghost*` is the same as `*pitch:demon,hall,slow*`:

![Inline presets](settings-inline-presets.png)

**Intro Stingers** greet regulars the first time they talk each stream:

![Intro stingers](settings-intro-stingers.png)

**Other** has the reading delay, the moderation switches, text
clean-up, limits on what tags can do, and the skip hotkey:

![Other settings](settings-other.png)

## Getting started

1. Unzip the release and run `YetAnotherChatReader.exe`. It runs on
   Windows 10 or 11.
2. Choose a voice on the **TTS** tab and press **Test**.
3. On the **Chat** tab, enter your Twitch channel (click
   **Connections** to add YouTube), click **Connect**, and tick
   **Enable TTS for chat**.
4. Sound bites are ready to go: chatters can type `*farts*`, `*bark*`,
   `*meow*` and more, and start music with `*music:sneak*`. Add your
   own audio files to the `soundbites` or `music` folder and name them
   in **Chat Settings**.

The app includes a Quick Start, a full Readme and an Inline Tags guide
under **Help**.
