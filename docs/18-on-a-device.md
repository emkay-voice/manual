# 18. Emkay on a device of its own

## The idea

**emkay-bootable** is Emkay as an image you boot: the same Emkay, with the
same skills and the same face, running on a device of its own with a screen,
a microphone and a speaker.

You write the image to an SD card or a USB stick, turn the device on, and it
says hello. Nothing is installed after the first start: OpenVoiceOS,
Emkay's skills, the wake word, speech recognition and a voice are all in the
image. Emkay hears and speaks on the device, and what you say stays there.

> **Early alpha.** Every image is built and started in a container before it
> is published, but it has not been tried on every device yet. Tell us how
> it goes ([Questions and ideas](#questions-and-ideas)).

A device is an **Emkay, not a house**. It can think
[with an Emkay Home](#where-emkay-thinks); the house itself has its own image
([chapter 19](19-a-house-from-a-stick.md)).

## The hardware

One script builds an image for each kind of device. They are the same Emkay;
each image only adds what its hardware needs.

| Image | For |
|---|---|
| `emkay-<version>-pi.img.xz` | a **Raspberry Pi 4 or 5** (2 GB or more; 4 GB is better) with a screen, a **USB microphone**, and sound through HDMI, the headphone jack or a USB speaker |
| `emkay-<version>-mark2.img.xz` | a **Mycroft Mark II** (SJ201 rev 10) or a **Mark II devkit** (SJ201 rev 6), with its microphones, speaker, screen, buttons and light ring |

**What it can do alone depends on its memory.** Every image installs the
whole Emkay, but thinking – every skill, the teachers, the games – takes about
3 GB. A device with **3 GB or more** (a Pi with 4 or 8 GB) thinks by itself. One
with **less** – a **Mark II** with 2 GB, a Pi with 1 or 2 GB – needs an
[Emkay Home](08-emkay-home.md) or a Home Assistant to think for it, and is
then the ears, the voice, the face and the buttons
([Where Emkay thinks](#where-emkay-thinks)). So a Mark II always leans on a
house or a Home Assistant – and one Emkay Home thinks for every small Emkay in
the home.

More devices can follow the same way. The images are on the
[releases page](https://github.com/emkay-voice/emkay-bootable/releases), with
`SHA256SUMS.txt` to check them against.

**Build your own.** The Pi image is the one for an Emkay you put together
yourself. [emkay.ai/makers](https://emkay.ai/makers) and
[emkay-reference](https://github.com/emkay-voice/emkay-reference) list parts
that work together – a Raspberry Pi 5, a ReSpeaker XVF3800 microphone board
with its speaker, and the 5″ Touch Display 2 – and cases to go round them:
[Emkay Capsule](https://github.com/emkay-voice/emkay-capsule) to print, and
[Emkay Brick](https://github.com/emkay-voice/emkay-brick) from LEGO® bricks.
A maker who sells one is welcome to; *makers* says how.

**Have a Mycroft Mark II?** It gets a second life as an Emkay – fittingly,
since Emkay's name is the Mark 1 and the Mark II said out loud.

**Already have Home Assistant?** You need no other image: the same one is
also an **Emkay Assist** for Home Assistant ([below](#where-emkay-thinks)),
and an Emkay Home connects to Home Assistant too ([chapter 8](08-emkay-home.md)).
Start with Assist, and try the house when you want the rest of OpenVoiceOS.

## Putting it on the device

1. Open [Raspberry Pi Imager](https://www.raspberrypi.com/software/), choose
   **Raspberry Pi 4** (or 5), then **Operating system → Use custom** and the
   image, and where to write it (32 GB or more, so there is room for an update):
   - **Raspberry Pi**: an SD card, a USB stick or an SSD.
   - **Mark II**: a **USB stick** – the Mark II starts from the USB port at
     the back.
2. When Imager asks about **OS customisation**, set your **Wi-Fi** and **time
   zone**. Leave the hostname empty (Emkay names itself) and the user as
   **emkay**. You don't need SSH: there is a terminal on the device's page
   (below). Want it anyway? Turn it on there with your public key.
3. **Raspberry Pi**: plug in the screen, microphone and speaker first, then
   the power. **Mark II**: put the stick in the back and turn it on.

The first start takes a few minutes longer while the system grows into the
whole stick. A Mark II devkit starts once more by itself the first time.

## Wi-Fi from your phone

No Wi-Fi set in Imager? Then Emkay opens a Wi-Fi of its own, **Emkay setup
NNNN**, and its screen shows a QR code for it. Scan it with your phone's
camera: the phone joins, a page opens by itself, and you pick your Wi-Fi and
type its password there – on the phone, never on Emkay's small screen. No
screen? Join *Emkay setup NNNN* from the phone's Wi-Fi list.

## Its name

Each Emkay names itself at its first start: **emkay-NNNN**, four digits from
the device's own serial number. Two Emkays in one house don't clash, and the
same device gets the same name again when it is written anew. A name set in
Imager is kept.

## Starting up

From the first second the screen shows **Emkay's start screen** – the eyes
looking around and blinking, and its name – just as Emkay in a browser starts.
The face comes when Emkay is ready to answer. On a Mark II the light ring
fills as it starts and turns green at the same moment.

Say **"Hey Emkay"** – *hey M K* – or press the button on top.

## The device's page

On a phone or computer on the same network, open **http://emkay-NNNN.local**:
the device's own page, which looks and works like the settings in Emkay and
Emkay Home. Under ⚙ are *Where Emkay thinks*, *The device* (its face, restart,
how it is), *Update*, *Emkay Assist* (when it is one) and *Emkay Dev*. You
unlock it once per visit: the device says four digits aloud. If the name isn't found (some Android phones and Windows PCs
don't know `.local` names), ask *"Hey Emkay, what's your IP address?"* and
open that address instead.

OpenVoiceOS' control panel ([chapter 6](06-control-panel.md)) is under
**Emkay Dev**, and not open to the network by itself: **Open the control
panel**, and it is open for an hour, in that browser only. On the device's own
screen no code is needed.

### The screen's corners

The face has the same corners in every mode, as in Emkay: **what happened?**
at top left, where it **listens** and **⚙** at top right – ⚙ opens the
device's page on the screen itself, no code needed, and *‹ Back* brings the
face back – and, where the device has the house's buttons, **⌂** at bottom
left. Bottom right is left to the face.

If you know OpenVoiceOS and want its panel as it is, *Emkay Dev* has **the
whole control panel**: OpenVoiceOS' own panel at
**http://emkay-NNNN.local:8500**, as in OVOS' own guide. It is off after a
flash. Turning it on takes the code the device says and the settings' code –
the panel's own token, as in Emkay; the first time you choose it. It stays on
until you turn it off again.


## Where Emkay thinks

The same image thinks in one of three ways, as Emkay in a browser does
([chapter 7](07-together.md)):

- **Here**, on the device – the whole Emkay, where there is memory for it
  (3 GB or more: a Raspberry Pi with 4 GB).
- **With the house** – an [Emkay Home](08-emkay-home.md) answers what you ask;
  the device is the ears, the voice and the face, and keeps
  [a few skills of its own](#with-the-house-what-stays-on-the-device).
  What it can't answer itself is sent to the house.
- **With Home Assistant** – *Emkay Assist*: Home Assistant's Assist hears and
  answers, and Emkay's face slides over your dashboard when you speak.

When the house or Home Assistant thinks, you also choose **what the device is**:

- **Display** – it hears, answers and shows its face, and the screen lives by
  itself: the screensaver, the house's buttons, the clock. A small OpenVoiceOS
  on the device runs those; everything else goes to the brain.
- **Speaker** – ears, mouth and face, and nothing more. With Home Assistant that
  is *Emkay Assist*: Home Assistant hears and speaks with its own pipeline.

Until you choose, a device is a display with the house and a speaker with Home
Assistant. **The face** is one setting too – Emkay, Visage, Mark 1, Buddy, Robot
and more – on *The device*, in every mode.

A device with less – a **Mark II** (2 GB) or a **Pi with 1 or 2 GB** – offers the
house and Home Assistant, and its screen asks at the first start: *where
should Emkay think?* Touch your choice, or scan the QR code and choose on your
phone.

On a phone or computer, *Where Emkay thinks* on the device's page
(**http://emkay-NNNN.local**) shows the same choices. From the phone, every change is confirmed
with four digits the device says aloud: only someone in the room can make it
listen for someone else.

**With the house:** *Find the house*, give the Emkay a name in the house,
type the device's code – and on the house page, *An Emkay wants to join*:
**Let it in**. (The house's *Add an Emkay* link works too.) A small device
also lets the house hear and speak for it, so it keeps its memory free; the
sound stays in your home.

**Log in to Home Assistant** once, on *Where Emkay thinks*: the device finds
Home Assistant's address by itself where it can (or you type it), and
**Log in to Home Assistant** opens Home Assistant's own login on your phone –
as its own apps do. The same login serves a speaker and a display.

**With Home Assistant, as a display:** the device hears and speaks itself, its
own skills answer what is theirs, and Home Assistant's Assist – the assistant
chosen there, an LLM too – answers the rest. In the Emkay device's ESPHome
options in Home Assistant, **allow the device to perform Home Assistant
actions**: that is how it asks. **⌂** shows the house's buttons – your
rooms and what is in them, from Home Assistant – filling the screen (the
face steps aside; a touch shows it small for a moment). The first time it
asks which room the screen stands in. From your login the device makes the
buttons a token of their own; you see it in Home Assistant under your
profile, as *Emkay emkay-NNNN – house buttons*, and can delete it there. ⌂
needs the login, as the rooms and devices are Home Assistant's to list –
without it the page says so.

**With Home Assistant, as a speaker (Emkay Assist):** Home Assistant finds the device by itself
(*Settings → Devices*) as *Emkay Assist emkay-NNNN*; the wake word and the pipeline are set there. On
*Emkay Assist* on the device's page you choose the dashboard (⌂ shows it), and what the screen shows when nobody talks:
**Emkay's face** (the default) or **the dashboard**, with the face coming
over it when you speak. What you said and the answer show as speech bubbles,
and a ringing timer shows its name – a tap stops it. The wake word starts as
*Hey Emkay*; if it wakes up by itself now and then, choose *Okay Nabu* in Home Assistant
for now. In the ESPHome entry's options, **allow the device to perform
Home Assistant actions** – until then Home Assistant never sends it its voice
pipeline.

### In Home Assistant

Every Emkay is also a device in Home Assistant, whatever it thinks with: Home
Assistant finds it under ESPHome by itself, with no integration to install
([ovos-PHAL-plugin-esphome](14-plugins.md)). There you find its **Firmware**
(the update, with *Install*), its **Brain**, what **the device is**, its
**Face**, *Restart*, *Restart the device*, *Turn off*, the screen's light and
its sensors. While OpenVoiceOS runs on it, also its voice: what it heard and
said, the volume, the microphone, and *Say* and *Ask* to type to it.

The connection is encrypted, and Home Assistant asks for a key when you add the
device. You find it on the device's page under **Device → In Home Assistant**,
with a button to copy it. If the device was in Home Assistant before it had a
key, Home Assistant asks for it after the update. You can make a new key in the
same place, or turn the encryption off on a network you trust.

### With the house: what stays on the device

A display that thinks with the house keeps the skills that are about itself and
its room: [Hygge](13-skills.md#home-and-everyday), the
[Home buttons](13-skills.md#home-and-everyday) and the clock. *"Show the home
buttons"* and *"what time is it?"* are answered on the device; everything else
goes to the house. When the house asks you something, your answer goes to the
house too, and *"stop"* stops both.

- **Screens.** What a skill in the house shows comes to the screen of the Emkay
  that asked, and a tap on it goes back to that skill.
- **Music.** The device searches the house's music and plays it itself.
- **⌂ in the corner** opens the house's buttons with one tap.

This is new in December 2026 and in the development images first. Tell us how it goes.

## Your language

One image speaks all of Emkay's languages. It starts in English; choose
another in the [control panel](#the-devices-page) (*language*) or in a ready-made setup (below).
What each language's skills understand is learnt while the image is built,
for all 13 of Emkay's languages, so a new language answers at once. The
speech is not: English's speech recognition and voice are in the image, and
another language's are downloaded the first time it is chosen (NVIDIA's
Parakeet for Danish, each language's own Piper voice) – so that first
switch needs the internet once.

## A ready-made Emkay

For a class, a library or ten Emkays that should be the same, the stick
takes one of the [profiles](17-profiles.md). After Imager has written it,
put a file on its boot partition (the one a PC can open):

- **`emkay-setup.txt`** with one line: a profile's name from
  [emkay.ai/profiles](https://emkay.ai/profiles/), or the https address of a
  setup file, or
- **`emkay-setup.json`**: the setup itself, as *Share my setup* makes it.

At the first start, before Emkay starts, its language, settings and skills are
laid in, the teachers given their learner, and the settings locked if the
profile says so. The file is then renamed `emkay-setup.applied.json`, so it
happens once.

## Without a screen

A Raspberry Pi with no screen connected shows its face on the network
instead: open **http://emkay-NNNN.local:8090** on a phone or a PC. It shows
what Emkay shows and says, and a tap makes it listen. Anyone on your network
can open it, just as anyone in the room could see a screen. Settings are not there.

## Updates

The stick has two sides and your own data beside them. An update is a whole new
image, written to the side that isn't running and started once **on trial**. If
Emkay comes up, it stays there; if not, the next start is the old side,
untouched. Your settings, name, Wi-Fi and the skills you added come along.

The device looks for a new version every day, and **Update** on the device's
page – or **Firmware** in Home Assistant – has the button: no terminal needed.
For those who like one, `sudo emkay-update check`, `sudo emkay-update apply`
and `emkay-update status` do the same. It needs a stick
or card of 32 GB or more.

## A terminal

The easy way is on the device's page: open **Emkay Dev**, say the code and
press **Open Emkay Terminal**. The [Emkay Terminal](16-terminal.md) you know
from Emkay opens in your browser, on the device, with nothing to set up. It
turns itself off after an hour, and works in every mode.

Emkay Dev also takes **a skill of your own**: the address of its git
repository (`https://github.com/you/ovos-skill-hello`) or its name on PyPI –
skills from [Emkay Blocks and Emkay Code](15-making-skills.md) too. It is
installed on the device, listed there to remove, and installed again after an
update.

**SSH, for those who want it.** It is off until you turn it on – in the
control panel, in Imager, or with a file named `authorized_keys` holding your
public key on the stick's boot partition. Then `ssh emkay@emkay-NNNN.local`.
The user is **emkay**, and its password is **emkay** until the first login,
which asks you to choose a new one. A keyboard on the device works too
(Ctrl+Alt+F2).

Inside it is **OpenVoiceOS the way ovos-installer and raspOVOS set it up**, so
what you know from OVOS works:

| | |
|---|---|
| `systemctl --user restart ovos` | start OVOS again, all of it |
| `systemctl --user status ovos-core` | one service: `ovos-messagebus`, `ovos-core` (also `ovos-skills`), `ovos-audio`, `ovos-media`, `ovos-listener`, `ovos-phal`, `ovos-gui-websocket` |
| `ologs` · `ovos-status` · `ovos-restart` | raspOVOS' shortcuts |
| `ovos-listen`, `ovos-say-to`, `ovos-config`, `ovos-tui` | OVOS' own tools |

And Emkay's own shell: type **`emkay`** – the same as in Emkay Terminal,
with `xray`, the skills and the bus. **`emkay-face`** shows the face right there
in the terminal, listening and talking ([ovos-gui-tui](14-plugins.md#for-developers)).

Emkay's own parts are system services: `emkay-screen` (the face),
`emkay-house-page` (the device's page), `emkay-panel` (the control panel),
`emkay-esphome` (the device in Home Assistant), `emkay-wifi`, `emkay-name`, `emkay-splash`,
`emkay-setup` and, on a Mark II, `emkay-board`.

## How it is made

The image is Raspberry Pi OS Lite (64-bit), built by GitHub Actions on
an ARM machine – no emulation. It takes **Emkay's own package list**, at a
pinned commit, so the device has what Emkay in a browser has: what only a
browser needs is left out, and what a device needs is added – OVOS' listener,
speech recognition on the device (onnx-asr), Piper's voices, mpv for music.
On a Pi a sound HAT is found by itself, with raspOVOS' scripts.
The intent model, the wake word and English's speech are downloaded while the
image is built, and every language's sentences are learnt then too, so the
first answer doesn't wait for the internet.

Emkay's screen is [ovos-gui-web](https://github.com/emkay-voice/ovos-gui-web)
([chapter 4](04-the-screen.md)), the face from Emkay in a browser, in Chromium full screen. On a Mark II, its
board – the SJ201 with its microphones, amplifier, buttons, mute switch and
light ring – is driven by OpenVoiceOS'
[leds-sj201-dkms](https://github.com/OpenVoiceOS/leds-sj201-dkms) kernel
drivers. The fan is set to stay quiet until the device gets warm, and Wi-Fi power
saving is off, so Emkay answers at once.

Before an image is published it is **started in a container**: the bus, the
skills, the control panel and the user services must come up, SSH must be off,
and nothing of a first start may be left in it (no machine id, no SSH keys, no
name). The same run asks every skill its own **golden sentences** in English
and Danish (the routing test, as in Emkay), and measures how much memory
Emkay uses.

The Mark II's microphone firmware (XMOS XVF3510) is in its image as Mycroft
shipped it, with a note on where it comes from; it is XMOS' and not under
Emkay's license.

## Questions and ideas

Ask in [Emkay Help](https://github.com/orgs/emkay-voice/discussions/categories/emkay-help);
something that doesn't work goes in
[emkay-bootable's issues](https://github.com/emkay-voice/emkay-bootable/issues).
Thank you to goldyfruit and OpenVoiceOS for the Mark II drivers and
ovos-installer, which this image learned from.

Repos: [emkay-bootable](https://github.com/emkay-voice/emkay-bootable) ·
[leds-sj201-dkms](https://github.com/OpenVoiceOS/leds-sj201-dkms) ·
[ovos-gui-web](https://github.com/emkay-voice/ovos-gui-web) ·
[emkay-home-bootable](https://github.com/emkay-voice/emkay-home-bootable)
