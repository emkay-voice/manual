# 1. What Emkay is

<img src="../images/pictures/promo.jpg" alt="Emkay's face and name, with emkay.ai, store.emkay.ai and dev.emkay.ai" width="640">

## The idea in one breath

Emkay is a voice assistant you open in a browser. It runs on a phone, a
tablet, a PC or a TV you already have, with nothing to install and nothing to
set up – and **what you say stays on the device**. Under the face it is a
complete, ordinary [OpenVoiceOS](https://openvoiceos.org) (OVOS), the open
voice assistant that grew out of Mycroft.

Open <https://app.emkay.ai>, wait while it starts, and say *"Hey Emkay"*.

Emkay is meant as an assistant that **stands somewhere in the house**: an old
tablet on the kitchen wall, a phone on its charger by the bed, the PC at work.
It is less a pocket assistant on the phone you carry all day, and more a
little friend that lives on a screen.

## The name

"Emkay" is **MK** said out loud – a nod to Mycroft's two famous devices, the
Mark 1 and the Mark II. Its face is the one from the Mark II Kickstarter,
round eyes that now and then squint into ovals. The wake word is *"Hey Emkay"*,
said like the English letters M K, in every language.

## What Emkay promises

| | |
|---|---|
| **Nothing to install** | A web page. No app store, no sideloading, no account. |
| **Nothing to set up** | The first start works on the defaults. Everything can be changed later. |
| **Nobody listening in** | Wake word, speech recognition and voice run on the device by default. |
| **Privacy you can check** | Emkay keeps a log of everything it contacts, and can go "local only". |
| **Free as in open** | Everything is on GitHub under Apache-2.0. Anyone can see how it works. |
| **The devices you have** | An old tablet works. A newer phone or a PC is faster. |

## Everything here is an alpha

Emkay, Emkay Home and almost everything around them are **early alphas**. Most
of it works, something new arrives all the time, and now and then something
breaks. While it is so:

- an update can change how a thing looks or works, and a setting may have to be
  chosen again;
- some skills are further along than others – a version number with an *a* in it
  (`0.1.0a5`) is an alpha, one without is a real release;
- Emkay runs OpenVoiceOS' own alpha channel, on purpose
  ([chapter 3](03-emkay-in-a-browser.md#versions)). When a new version doesn't
  work for you, [app.emkay.ai/boot](https://app.emkay.ai/boot/) has the earlier ones.

Tell us when something breaks, in
[Emkay Help](https://github.com/orgs/emkay-voice/discussions/categories/emkay-help).
That is how it gets better.

## How Emkay is built: close to OpenVoiceOS

Emkay is not a new assistant. It is **stock OpenVoiceOS** – the same core,
the same skills, the same control panel as an OVOS installed with
ovos-installer – compiled so it can run in a browser. The guiding rule:

> Stay as close to OVOS as possible. Deviate only where the browser forces
> it, and then do it the OVOS way – as a plugin, so others can use it too.

That has a nice side effect. Almost everything emkay-voice makes is an
ordinary OVOS skill or plugin that works on *any* OpenVoiceOS: a Raspberry Pi,
a Mark II, a server. What turns out well is offered back to OpenVoiceOS.

## The family

Emkay has grown into a small ecosystem. Each part has its own job, and each
can be used on its own.

<img src="../images/diagrams/family.svg" alt="The Emkay family" width="760">

| | Part | What it is | Where |
|---|---|---|---|
| <img src="../images/icons/emkay.png" width="40"> | **Emkay** | OpenVoiceOS in a browser, with the face | [app.emkay.ai](https://app.emkay.ai) · [emkay](https://github.com/emkay-voice/emkay) |
| <img src="../images/icons/emkay-home.png" width="40"> | **Emkay Home** | the house's own OpenVoiceOS, optional – ties the Emkays together, lends them the home, can do the heavy lifting | [emkay.ai/home](https://emkay.ai/home/) · [emkay-home](https://github.com/emkay-voice/emkay-home) |
| <img src="../images/icons/my.png" width="40"> | **My Emkay** | your own Emkays as one: settings, skills and what they remember | [my.emkay.ai](https://my.emkay.ai) · [my](https://github.com/emkay-voice/my) |
| <img src="../images/icons/store.png" width="40"> | **Emkay store** | the skills that work in Emkay, in your language | [store.emkay.ai](https://store.emkay.ai) · [store](https://github.com/emkay-voice/store) |
| <img src="../images/icons/dev.png" width="40"> | **Emkay Dev** | make skills: with blocks (Emkay Blocks) or code (Emkay Code) | [dev.emkay.ai](https://dev.emkay.ai) · [dev](https://github.com/emkay-voice/dev) |
| <img src="../images/icons/design-kiosk.png" width="40"> | **Kiosk and Capsule** | guides for giving Emkay a screen of its own, and a 3D-printable stand | [emkay.ai/kiosk](https://emkay.ai/kiosk/) · [emkay-kiosk](https://github.com/emkay-voice/emkay-kiosk) · [emkay-capsule](https://github.com/emkay-voice/emkay-capsule) |

And around them: the skills and plugins, each in its own repo, described in
chapters [13](13-skills.md) and [14](14-plugins.md).

<img src="../images/pictures/kiosk-tablet.jpg" alt="A tablet on a kitchen wall showing Emkay's face" width="300"> <img src="../images/pictures/capsule.jpg" alt="The Emkay Capsule, a round stand for a phone" width="300">

## Where things live

- **emkay-voice** on GitHub is the organisation. Each skill or plugin has its
  own repo with OpenVoiceOS' normal name (`ovos-skill-…`, `ovos-PHAL-plugin-…`);
  Emkay's own parts have short names (`emkay`, `dev`, `blocks`, `store`, `my`).
- **Discussions** are in one place: [emkay-voice/emkay](https://github.com/emkay-voice/emkay/discussions).
- **Releases** go to PyPI, like any OVOS package, so any OVOS device can `pip install` them.
- **Thirteen languages**: the OpenVoiceOS languages that are at least 80 %
  translated – English, Danish, German, Dutch, French, Spanish, Italian,
  Portuguese (Portugal and Brazil), Catalan, Galician and Basque – and
  Swedish, machine translated. Norwegian follows when OpenVoiceOS' skills speak it.

## Where to go next

If you have never looked under the bonnet of a voice assistant, read
[OpenVoiceOS in ten minutes](02-openvoiceos.md) next. The rest of the manual
leans on its words.
