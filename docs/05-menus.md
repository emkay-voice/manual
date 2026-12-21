# 5. Emkay's menus

## The idea: three levels

Emkay should be easy for someone who has never set up anything, and still let
a nerd change everything. So the settings live on three levels, the same in
Emkay and in Emkay Home:

<img src="../images/diagrams/menus.svg" alt="Three levels: Emkay's own menus, the control panel, and Advanced in the control panel" width="760">

1. **Emkay's own menus** – only the light, simple, super-easy things. What
   most people ever need: where Emkay listens, microphone and speaker,
   joining My Emkay or the house.
2. **The control panel** – everything, explained, for everyone who wants more.
3. **Advanced** in the control panel – the most advanced, folded away.

Everything you can change in Emkay's menus (or by voice) can also be changed in
the control panel. Emkay's menus are a short way to the same settings, not a
second set of settings.

## The screen and its three corners

Emkay's screen is the face. Around it are three corner icons, each with one job. They are faint at rest, open up with a short word when something happens, and a tap opens what the icon is about:

| Corner | Icon | Opens |
|---|---|---|
| **Top left** | how the last question went (green when answered, amber when nobody understood) | **What just happened?** – also opened by tapping the caption under the face |
| **Top right** | the **listening icon** – shows *where* Emkay listens | **Where does Emkay hear, speak and think?** |
| **Top right** | ⚙ | **Emkay's settings** |

Tapping the face starts listening, just like saying *"Hey Emkay"*.

### What just happened?

<img src="../images/icons/ovos-skill-guardian.png" width="48" align="right">

One card per question, live, as it happens: what Emkay **heard**, how it
**understood** it (which skill took it, or that nobody did), what it
**answered**, and what left the device meanwhile. It is the same
thing [ovos-tui-client](https://github.com/OpenVoiceOS/ovos-tui-client) shows
in a terminal, for everyone – and very useful when making skills. Guardian
can say it out loud too: *"What just happened?"*.

#### X-ray: how Emkay understood it

At the bottom of the cards, **X-ray** goes one level deeper, sentence by
sentence (‹ › for the one before and after). It shows every step of OVOS'
pipeline the sentence went through – stop, conversation, Adapt, Padatious, m2v,
questions, music, Home Assistant, last resort – each with a line on what it
does, how sure it had to be (*must be very sure*, *may guess*), which skill it
guessed and who **won**. What was tidied up before the pipeline, what left the
house, and what Emkay said are there too.

For the curious there is more: **Show the code** opens the function in the
skill that did the work, with the lines that answer marked, and **Follow the
code** steps through it line by line, with its variables – slowly, or a step
at a time. It is what the [AI Teacher](12-learning.md) uses as its textbook, and
what [Emkay Terminal's](16-terminal.md#what-happened-with-that-question-xray)
`xray` command prints.

### The listening icon: where does Emkay hear, speak and think?

<img src="../images/icons/design-hears.png" width="48" title="Hears"> <img src="../images/icons/design-speaks.png" width="48" title="Speaks"> <img src="../images/icons/design-thinks.png" width="48" title="Thinks">

The icon itself tells you where your voice goes, so you don't have to open
anything to know:

| The icon says | Means |
|---|---|
| *On this device* | the default – nothing you say leaves the device |
| *In the browser, on this device* | the browser's own recognition, running locally |
| *The browser's speech service* (amber) | the browser sends the sound to its maker's service |
| *Sending to OpenVoiceOS' public servers* | you chose the servers |
| *Your Emkay Home* | the house hears for this device |
| a green shield | **Local only** is on |

Opening it gives one menu per job, the same shape each time:

- **Hears** – speech recognition: on the device, the browser's own, OpenVoiceOS' servers or the house.
- **Speaks** – the voice: on the device, the browser's own voices, the servers or the house.
- **Thinks** – *Where should Emkay think?*
  - **Here on this device** (the default). Under it, the switches that stay
    with Emkay's own brain: **In My Emkay**, **Share with the house**,
    **Ask the house's assistant when I don't know**, and the link to Home Assistant.
  - **Emkay Home** – the house thinks; this device listens and speaks as its
    satellite, and starts in seconds.
  - **Home Assistant thinks** – Emkay is an Assist device in your Home Assistant.
- **Emkay Light** – for a device with little memory: lighter speech, and the
  offline Wikipedia and listening to the room left out. Emkay turns it on by
  itself if the device runs out of memory while it learns to hear, and says so;
  switching starts Emkay again. Better recognition can be had with the
  browser's own – but then the sound goes to the browser's maker, and the
  menu says that too.
- **Local only** – go offline: nothing you say leaves the device ([chapter 11](11-privacy.md)).
- **What was sent out?** – the network log, day by day.

The wake word always listens on the device. Audio plugins that listen to the
room (auto volume, good manners) also stay on the device – the menu says so.

### ⚙ Emkay's settings

<img src="../images/pictures/settings-menu.jpg" alt="Emkay's settings on the screen beside the face: nine tiles – Sound, Screen, Privacy – where Emkay listens, My Emkay, The house, Skill store, Backup, About Emkay and Control panel" width="760">

⚙ is a page on the screen, beside the face, like any skill's page. It is a
grid of at most eight tiles and **Control panel** last:

- **Sound** – which microphone and which speaker. If the chosen one is
  unplugged, Emkay uses the device's own and says so – and goes back when it returns.
- **Screen** – full screen, keep the screen on, install as an app, which
  **face** Emkay has, **speech bubbles**, whether screensavers fill the screen,
  and **bedtime** – when Emkay sleeps at night. All of it is in
  [chapter 4](04-the-screen.md#the-settings).
- **Privacy – where Emkay listens** – the same as the listening icon (above).
- **My Emkay** (your Emkays as one) and **The house** (borrow the lights and
  more from the house's devices). Joining is as easy as scanning a QR code.
- **Skill store** – find and add more skills, in a page of its own.
- **Backup** – **Save my whole Emkay** to a file locked with a passphrase,
  **Restore from a file**, and **Share my setup** as a link
  ([chapter 17](17-profiles.md)). Saving and restoring are behind the settings
  lock; sharing never holds a code. Ready-made setups to try are on
  [emkay.ai/profiles](https://emkay.ai/profiles/).
- **About Emkay** – who made it and what it stands on, the version and the
  links. And one switch: **Show Emkay Dev**.
- **Control panel** – everything else (below).
- **Emkay Dev** – for developers: skills installed **From GitHub**, the
  **Terminal** ([chapter 16](16-terminal.md)), **This Emkay on the map** –
  [OVOS Atlas](https://emkay.ai/atlas/)' map of what is installed in this
  Emkay and how it talks, where you can follow a sentence – and **Show log**. A tile after
  the others, only there when it is switched on (below).

**The tiles are the control panel's.** Every tile is one of the control
panel's pages – the ones Emkay pins (`webui.pages.pinned`, [chapter 6](06-control-panel.md#on-the-screen)).
Another distribution pins its own, and gets its own ⚙. Each page opens on the
screen with its title, **‹** back to ⚙ and **×** to close, the same everywhere.

**Control panel** opens the whole menu, on the screen too: the pages the
screen can draw, grouped as in the panel, the advanced ones folded away – and
last one row, **OVOS control panel**, which opens the panel itself in a page,
for the advanced tools that only the panel has (the settings editor, intents,
servers …).

<img src="../images/pictures/settings-all.jpg" alt="The control panel's whole menu on the screen: groups of pages, Skill settings, Maintenance with Skills and Plugins, and last the row OVOS control panel" width="760">

**Emkay Dev is a visible switch, not a secret.** There are no hidden taps in
Emkay: an open assistant shows what it can do. Emkay Dev is off at first, so
the menu stays simple, and you turn it on in *About Emkay*. It turns on by
itself the first time a skill comes from GitHub, Emkay Blocks or Emkay Code –
then you are a developer already. Switched off, it stays off. Installing from
Blocks, Code or a GitHub link works either way.

At the bottom a small line tells whether Emkay's files are **kept on this
device**, or whether the browser may clear them – then keep a backup (control
panel → Backup).

A few things are offered once, beside ⚙, when they make sense: **install as an
app** (on an iPhone: Share → Add to Home Screen), your **music folder** (the
browser asks once per start before Emkay may play from it), and **tap to allow**
when a skill wants a sensor such as the camera or motion.

<br clear="all">

## The settings lock

The control panel can have an **access code** (its token). When it is set, the
**settings are locked** – so an Emkay in a reception or a child's room can't be
changed by anyone passing by. One code, one unlock: unlocking in Emkay's menu
also unlocks the control panel, and the other way round.

- Unlocked, the settings lock again by themselves after **10 minutes** – unless
  you tick **Keep settings unlocked**. **Lock** locks them at once.
- Only what can do harm is locked. The **screen** is never locked (full screen,
  keep it on, the face, speech bubbles, bedtime), and neither is the listening icon's *what is chosen*.
- **Going offline and online** never needs the code, nor does Guardian asking
  *"shall I go online and try again?"*. Privacy must always be one tap away.
- The [terminal](16-terminal.md) sits behind the lock too.

Locked, a page on the screen asks for the code right where the page would be,
in the same look, and opens once it is right. With no code yet, **Set a code**
asks for the first one the same way – twice, so a typo doesn't lock you out.

## The first start

The first screen tells in one line what the defaults are – your device's
language, speech and a voice on the device, *"Hey Emkay"* – and offers two
buttons: **Start** on the defaults, or **Set up**: first where Emkay should
think, then the control panel's own setup guide, step by step on one page of
the screen – the code, the language, the voice, how it speaks and a try
(limited to what works in a browser). On a device with little memory it also says that this one runs
**Emkay Light**. Either way, everything can be changed later.

## When something goes wrong: versions and safe mode

[app.emkay.ai/boot](https://app.emkay.ai/boot/) is the way in when Emkay won't
start, or a new version doesn't work on your device:

- **Choose a version** – the newest (updated often), the newest **stable**
  release, or one of a few earlier ones Emkay keeps. *Just this once*, or *Stay
  on this version* so Emkay doesn't move on by itself. A version that crashed
  on this device is marked so. Test builds of changes that aren't in Emkay yet
  are there too, for those who help test.
- **Safe mode** starts Emkay without the skills you installed, on default
  settings, and saves nothing – for when a skill gets in the way. A button on
  the face says *start normally* when you are done.

## By voice

Most of the menus have a voice too:

| Say | Done by |
|---|---|
| *"Go offline"* / *"Go online"* / *"Are you online?"* | Guardian |
| *"What did you send out today?"* / *"Who hears what I say?"* | Guardian |
| *"Go full screen"* / *"Keep the screen on"* / *"Install yourself as an app"* | Kiosk |
| *"Find a skill for the weather"* / *"Install the joke skill"* | Skill store |
| *"Sync with my other devices"* / *"Which devices are you together with?"* | My devices |

Where it is in the code: [`web/app.js`](https://github.com/emkay-voice/emkay/blob/main/web/app.js),
[`privacy.js`](https://github.com/emkay-voice/emkay/blob/main/web/privacy.js),
[`connections.js`](https://github.com/emkay-voice/emkay/blob/main/web/connections.js),
[`happened.js`](https://github.com/emkay-voice/emkay/blob/main/web/happened.js),
[`activity.js`](https://github.com/emkay-voice/emkay/blob/main/web/activity.js),
[`xray.js`](https://github.com/emkay-voice/emkay/blob/main/web/xray.js),
[`lock.js`](https://github.com/emkay-voice/emkay/blob/main/web/lock.js),
[`gui-web.js`](https://github.com/emkay-voice/emkay/blob/main/web/gui-web.js) (the screen, [chapter 4](04-the-screen.md)),
[`boot/`](https://github.com/emkay-voice/emkay/tree/main/web/boot),
[`brains/`](https://github.com/emkay-voice/emkay/tree/main/web/brains); the words in
[`locale/`](https://github.com/emkay-voice/emkay/tree/main/locale).
