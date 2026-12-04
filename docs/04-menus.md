# 4. Emkay's menus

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

A short story of the last thing you said, lane by lane: what Emkay **heard**,
how it **understood** it (which skill took it, or that nobody did), what it
**answered**, and what went out on the **network** meanwhile. It is the same
thing [ovos-tui-client](https://github.com/OpenVoiceOS/ovos-tui-client) shows
in a terminal, for everyone – and very useful when making skills. Guardian
can say it out loud too: *"What just happened?"*.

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
  - **Emkay Home** – the house thinks; this device is its satellite.
  - **Home Assistant thinks** – Emkay is an Assist device in your Home Assistant.
- **Local only** – go offline: nothing you say leaves the device ([chapter 10](10-privacy.md)).
- **What was sent out?** – the network log, day by day.

The wake word always listens on the device. Audio plugins that listen to the
room (auto volume, good manners) also stay on the device – the menu says so.

### ⚙ Emkay's settings

<img src="../images/pictures/settings-menu.jpg" alt="Emkay's settings: sound with microphone and speaker, screen, skill store, control panel and About Emkay" width="300" align="right">

- **Connections** – **My Emkay** (your Emkays as one) and **The house**
  (borrow the lights and more from the house's devices). Joining is as easy as
  scanning a QR code.
- **Sound** – which microphone and which speaker.
- **Screen** – full screen, keep the screen on, install as an app.
- **Skill store** – find and add more skills.
- **Control panel** – language, voice, wake word, skills and everything else.
- **About Emkay** – who made it and what it stands on, the version, and for
  developers: skills installed **From GitHub** and **Show log**.

<br clear="all">

## One code for everything

The control panel can have an **access code** (its token). When it is set,
Emkay's own settings ask for the same code – so an Emkay in a reception or a
child's room can't be changed by anyone passing by. Two things never need
the code: **going offline and online**, and Guardian asking *"shall I go
online and try again?"*. Privacy must always be one tap away.

## The first start

The first screen offers two buttons: **Start** on the defaults, or **Set up**
with the control panel's own setup guide (limited to what works in a browser).
Either way, everything can be changed later.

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
[`brains/`](https://github.com/emkay-voice/emkay/tree/main/web/brains); the words in
[`locale/`](https://github.com/emkay-voice/emkay/tree/main/locale).
