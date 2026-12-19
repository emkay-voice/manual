# 18. Emkay on a Mark II or a Raspberry Pi

## The idea

Emkay's name is the Mark 1 and the Mark II said out loud – and with
**emkay-bootable** it comes home: the same Emkay, with the same skills,
running on the device itself. On a **Mycroft Mark II** with its microphones,
its speaker, its screen, its buttons and its light ring; on a **Raspberry Pi**
with the screen, speaker and microphone you give it.

It is an image you write to a USB stick or an SD card. You turn the device
on, and it says hello. Nothing is installed after the first start: OpenVoiceOS,
Emkay's skills, the wake word, speech recognition and a voice are all in the
image. Emkay hears and speaks on the device, and what you say stays there.

> **Early alpha.** Every image is built and started in a container before it
> is published, but it has not been tried on every Mark II yet. Tell us how
> it goes ([Questions and ideas](#questions-and-ideas)).

An Emkay on a Mark II is an **Emkay, not a house**. It can think
[with an Emkay Home](#where-emkay-thinks); the house itself has its own image,
[emkay-home-bootable](https://github.com/emkay-voice/emkay-home-bootable).

## The two images

| Image | For |
|---|---|
| `emkay-<version>-mark2.img.xz` | a **Mycroft Mark II** (SJ201 rev 10) or a **Mark II devkit** (SJ201 rev 6) |
| `emkay-<version>-pi.img.xz` | a **Raspberry Pi 4 or 5** (2 GB or more; 4 GB is better) with a screen, a **USB microphone**, and sound through HDMI, the headphone jack or a USB speaker |

Both are built the same way from the same script; the Mark II image adds the
Mark II's own board. They are on the
[releases page](https://github.com/emkay-voice/emkay-bootable/releases), with
`SHA256SUMS.txt` to check them against.

## Putting it on the device

1. Open [Raspberry Pi Imager](https://www.raspberrypi.com/software/), choose
   **Raspberry Pi 4** (or 5), then **Operating system → Use custom** and the
   image, and where to write it (16 GB or more):
   - **Mark II**: a **USB stick** – the Mark II starts from the USB port at
     the back.
   - **Raspberry Pi**: an SD card, a USB stick or an SSD.
2. When Imager asks about **OS customisation**, set your **Wi-Fi** and **time
   zone**. Leave the hostname empty (Emkay names itself) and the user as
   **emkay**. Turn on **SSH** only if you want to log in from another machine.
3. **Mark II**: put the stick in the back and turn it on. **Raspberry Pi**:
   plug in the screen, microphone and speaker first, then the power.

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
same Mark II gets the same name again when it is written anew. A name set in
Imager is kept.

## Starting up

From the first second the screen shows **Emkay's start screen** – the eyes
looking around and blinking, and its name – just as Emkay in a browser starts.
The face comes when Emkay is ready to answer. On a Mark II the light ring
fills as it starts and turns green at the same moment.

Say **"Hey Emkay"** – *hey M K* – or press the button on top.

## The control panel

On a phone or computer on the same network, open **http://emkay-NNNN.local**:
OpenVoiceOS' control panel ([chapter 6](06-control-panel.md)), in Emkay's
colours. The first time, it asks you to choose a password, so nobody can
change your Emkay without it. If the name isn't found (some Android phones and
Windows PCs don't know `.local` names), ask *"Hey Emkay, what's your IP
address?"* and open that address instead.

**SSH is off** until you turn it on – in the control panel, or in Imager.

## Where Emkay thinks

The same image thinks in one of three ways, as Emkay in a browser does
([chapter 7](07-together.md)):

- **Here**, on the device – the whole Emkay, where there is memory for it
  (a Raspberry Pi with 4 GB or more).
- **With the house** – an [Emkay Home](08-emkay-home.md) runs every skill; the
  device is the ears, the voice and the face. What is heard is sent to the
  house.
- **With Home Assistant** – *Emkay Assist*: Home Assistant's Assist hears and
  answers, and Emkay's face slides over your dashboard when you speak.

A **Mark II** has 2 GB – too little for the whole Emkay – so it offers the
house and Home Assistant, and its screen asks at the first start: *where
should Emkay think?* Touch your choice, or scan the QR code and choose on your
phone.

On a phone or computer, **http://emkay-NNNN.local:8080** – *Where Emkay
thinks* – shows the same choices. From the phone, every change is confirmed
with four digits the device says aloud: only someone in the room can make it
listen for someone else.

**With the house:** *Find the house*, give the Emkay a name in the house,
type the device's code – and on the house page, *An Emkay wants to join*:
**Let it in**. (The house's *Add an Emkay* link works too.) Not from the
house yet: the skills' own screens, and music.

**With Home Assistant:** Home Assistant finds the device by itself
(*Settings → Devices*); the wake word and the pipeline are set there. On
**http://emkay-NNNN.local** you log the screen in to Home Assistant from your
phone and choose the dashboard.

## Your language

One image speaks all of Emkay's languages. It starts in English; choose
another in the [control panel](#the-control-panel) (*language*) or in a ready-made setup (below).
What each language's skills understand is learnt while the image is built,
for all 13 of Emkay's languages, so a new language answers at once. The
speech is not: English's speech recognition and voice are in the image, and
another language's are downloaded the first time it is chosen (NVIDIA's
Parakeet for Danish, each language's own Piper voice) – so that first
switch needs the internet once.

## A ready-made Emkay

For a class, a library or ten Mark IIs that should be the same, the stick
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

## Logging in – the OpenVoiceOS way

The user is **emkay**, and its password is **emkay** until the first login,
which asks you to choose a new one. Log in on the device (a keyboard,
Ctrl+Alt+F2) or, with SSH on, `ssh emkay@emkay-NNNN.local`.

Inside it is **OpenVoiceOS the way ovos-installer and raspOVOS set it up**, so
what you know from OVOS works:

| | |
|---|---|
| `systemctl --user restart ovos` | start OVOS again, all of it |
| `systemctl --user status ovos-core` | one service: `ovos-messagebus`, `ovos-core` (also `ovos-skills`), `ovos-audio`, `ovos-media`, `ovos-listener`, `ovos-phal`, `ovos-gui-websocket` |
| `ologs` · `ovos-status` · `ovos-restart` | raspOVOS' shortcuts |
| `ovos-listen`, `ovos-say-to`, `ovos-config`, `ovos-tui` | OVOS' own tools |

And Emkay's own terminal: type **`emkay`** – the same
[Emkay Terminal](16-terminal.md) as in the browser, with `xray`, the skills
and the bus.

Emkay's own parts are system services: `emkay-screen` (the face),
`emkay-panel` (the control panel), `emkay-wifi`, `emkay-name`, `emkay-splash`,
`emkay-setup` and, on a Mark II, `emkay-board`.

## How it is made

The image is Raspberry Pi OS Lite (64-bit), built by GitHub Actions on
an ARM machine – no emulation. It takes **Emkay's own package list**, at a
pinned commit, so a Mark II has what Emkay in a browser has: what only a
browser needs is left out, and what a device needs is added – OVOS' listener,
speech recognition on the device (onnx-asr), Piper's voices, mpv for music.
The intent model, the wake word and English's speech are downloaded while the
image is built, and every language's sentences are learnt then too, so the
first answer doesn't wait for the internet.

Emkay's screen is [ovos-gui-web](https://github.com/emkay-voice/ovos-gui-web)
([chapter 4](04-the-screen.md)), the face from Emkay in a browser, in Chromium full screen. The Mark II's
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

The microphone board's firmware (XMOS XVF3510) is in the image as Mycroft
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
