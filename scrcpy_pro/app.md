<img src="logo.png" alt="scrcpy pro logo" width="128">

# scrcpy pro

Mirrors and controls your Android phones and tablets from a Windows PC,
each one in its own tab. scrcpy pro finds your devices over USB or
Wi-Fi, remembers them, and shows each screen live in a tab. You use the
device with the mouse and keyboard, hear its sound on the PC and can
record it to a video file. It builds on the scrcpy server, so nothing is
installed on the phone and no account is needed. It is free software
under the Apache License 2.0.

![A Pixel 8 Pro mirrored in a tab of scrcpy pro](mirror.png)

## Highlights

- **Every device in its own tab.** Mirror several phones at once and
  switch between them like browser tabs. Drag a tab out into its own
  window and dock it back later; the mirror keeps running.
- **Two phones side by side.** Dual pane shows two phones in one tab, each
  with its own buttons, so you can use both without switching tabs.
- **Wireless without the fuss.** **Detect** finds your devices and
  reconnects the ones you used before. With *Force Wireless ADB* a phone
  plugged in by USB switches itself to Wi-Fi, so the cable is free
  again. Android 11 and newer phones can pair over Wi-Fi with a pairing
  code, no cable at all.
- **Use the phone from the PC.** Click to tap, drag to swipe, scroll
  with the wheel, and type with your keyboard. Ctrl or Shift plus a
  click adds a second finger for pinch and rotate. The right button is
  Back and the middle button is Home. Copy and paste work in both
  directions.
- **A real keyboard if you want one.** With *Physical Keyboard (UHID)*
  the phone sees a USB keyboard, so every key and shortcut works and
  your phone's own keyboard layout applies.
- **Sound on the PC.** *Forward Audio* plays the device's sound through
  your PC's speakers or headphones (Android 11 and newer).
- **Record and capture.** **Record** saves the mirror, with its sound,
  to an `.mkv` or `.mp4` file without re-encoding. **Shot** saves the
  current screen as a PNG.
- **Remembers each device.** Give a device a nickname, have it connect
  or start mirroring when the app starts, and give it its own quality
  settings.
- **Easy on the PC.** The video is drawn with OpenGL, and *Hardware
  Decoding* lets the graphics card decode it.
- **Everything in view.** The Console tab shows every command the app
  runs and everything the device reports, so you can see what went
  wrong when something does.

## A quick tour

### Devices and the console

The sidebar lists your devices with their address, Android version and
battery level. A green dot means online, and **LIVE** marks a device
being mirrored. Below the list are a manual connection box and the
mirroring options. Right-click a device for more: connect in an
external scrcpy window, rename it, take a screenshot, switch it from
USB to Wi-Fi or forget it.

![The device list and the Console tab](devices.png)

### Session tabs

Each mirrored device gets a tab with a column of buttons beside the
video: Home, Back, Recents, Power, screen on/off, volume, rotate,
screenshot, record, and the *Keys* toggle for keyboard capture. **Stats**
adds a line with the video size, frame rate and bitrate:

![A session tab with the Stats line showing](stats.png)

F11 shows the current tab full screen. Ctrl+Alt+Esc gives the keyboard
back to the PC when keyboard capture is on.

### Two phones in one tab

Press **Layout…** in the sidebar and choose *Dual pane* to see two phones
side by side. Each phone keeps its own column of buttons on its outer
edge, and what you type goes to the phone you clicked last:

![Two phones side by side in one tab](dual-pane.png)

Pick which phone goes left and which goes right, or press **Swap**. A
phone that is not mirrored yet connects when you press **Apply**. The app
remembers the layout and the two phones:

![The Layout window with two phones picked](layout.png)

### Options for one device

Right-click a device and choose **Options override…** to give it a
nickname, connect or mirror it at startup, and set its own options
instead of the sidebar's:

<img src="device-options.png" alt="The Options override window for one device" width="420">

### Pairing over Wi-Fi

**Pair new device…** connects an Android 11 or newer phone without a
cable. On the phone open Settings → Developer options → Wireless
debugging → *Pair device with pairing code*, then type the address and
code it shows:

![The Pair new device window](pair.png)

### Settings

Fonts and colours for the interface and the console, where screenshots
and recordings go, and whether the app minimises to the tray:

![The Settings window](settings.png)

## Getting started

1. On the phone, turn on Developer options (tap *Build number* in
   Settings → About phone seven times), then turn on *USB debugging*.
2. Download `scrcpy_pro-0.3.3-win64.zip` and unzip it anywhere. It
   needs 64-bit Windows 10 or 11 and about 190 MB of disk space. There
   is no installer; adb and the scrcpy server are included.
3. Start `scrcpy_pro.exe`. The app is not code-signed, so Windows may
   show "Windows protected your PC". Click **More info**, then
   **Run anyway**.
4. Plug the phone in by USB and allow USB debugging when the phone
   asks. Press **Detect Wireless Devices** (F5), select the device and
   press **Connect** (F6).
5. The phone appears in a new tab. With *Force Wireless ADB* on (the
   default) it moves to Wi-Fi first, and you can unplug the cable.

Your settings and devices are kept in `%LOCALAPPDATA%\scrcpy_pro`.

A Linux build (`scrcpy_pro-0.3.3-linux-x64.tar.gz`) and the source code
are on GitHub too. The Linux build needs
your distribution's Qt 6 and FFmpeg, and has not been tried with a phone
yet.

## Good to know

- On Android 10 and older there is no sound, and pairing over Wi-Fi
  needs a USB cable first.
- When the phone's screen does not change, the Stats line shows 0 fps.
  Android only sends a new picture when something moves.
- AV1 video works only in an external scrcpy window, which needs the
  stock scrcpy program (not included).
- Sound plays on the PC's default output.
