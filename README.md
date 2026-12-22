# <img src='images/icons/emkay.png' width='50' height='50' style='vertical-align:bottom'/> The Emkay family – a manual

What Emkay is, how the parts fit together, and what every skill and plugin
in [emkay-voice](https://github.com/emkay-voice) does. It is a technical
manual written to be read from the start: every chapter first tells **what the
idea is**, and only then **how it works**. You don't need to be a developer
to follow it. You need to be curious.

Read it on **[emkay.ai/manual](https://emkay.ai/manual/)** or right here on GitHub.

This manual explains. For the complete reference – every component, every
bus message and every setting, made from the code every night – there is the
**[technical manual](https://emkay.ai/technical-manual/)**.

<img src="images/diagrams/family.svg" alt="The Emkay family: Emkay, Emkay Home, My Emkay, the store, Emkay Dev, kiosk and capsule, and emkay-voice's skills and plugins – all built on OpenVoiceOS" width="760">

## Contents

**The idea**

- 1. [What Emkay is](docs/01-the-idea.md) – the idea, the name, the principles, the family
- 2. [OpenVoiceOS in ten minutes](docs/02-openvoiceos.md) – the bus, skills, plugins and the pipeline, explained gently

**Emkay**

- 3. [Emkay in a browser](docs/03-emkay-in-a-browser.md) – how a whole assistant runs in a web page
- 4. [The screen](docs/04-the-screen.md) – the face that makes room: pages, speech bubbles, questions, music, video and faces; and how a skill uses it
- 5. [Emkay's menus](docs/05-menus.md) – the corners, ⚙, Hears, Speaks and Thinks; versions and safe mode at /boot
- 6. [The control panel](docs/06-control-panel.md) – where everything else is set

**Several Emkays**

- 7. [Emkays together](docs/07-together.md) – three ways, and My Emkay
- 8. [Emkay Home](docs/08-emkay-home.md) – the house's own OpenVoiceOS
- 9. [Sharing and lending](docs/09-sharing-and-lending.md) – peers: borrowing what a browser can't do
- 10. [The home](docs/10-the-home.md) – lights and heat from every brand, in one home

**Trust**

- 11. [Privacy you can check](docs/11-privacy.md) – Guardian, the network log and local only

**Learning**

- 12. [Learning with Emkay](docs/12-learning.md) – the teachers: school subjects, talks about me and others, safe and calm

**Reference**

- 13. [The skills](docs/13-skills.md) – every skill, with its icon
- 14. [The plugins](docs/14-plugins.md) – every plugin, with its icon
- 15. [Making skills](docs/15-making-skills.md) – Emkay Dev, Blocks, Code, the store and the house rules
- 16. [Emkay Terminal](docs/16-terminal.md) – a shell into Emkay, for those who love one
- 17. [Ready-made profiles](docs/17-profiles.md) – one link for a tester, a class or a reception
- 18. [Emkay on a device of its own](docs/18-on-a-device.md) – a bootable image: a Raspberry Pi you build, a Mycroft Mark II – the device itself is the Emkay
- 19. [A house from a stick](docs/19-a-house-from-a-stick.md) – Emkay Home on a Raspberry Pi or an old PC, step by step with pictures
- 20. [Words](docs/20-words.md) – a small dictionary
- 21. [Thanks](docs/21-thanks.md) – to Mycroft, OpenVoiceOS and everything Emkay stands on

## Keeping it true

The manual describes what is built, not what is planned. When a repo changes
how something works, the chapter that tells about it is changed too – in the
same week. Each chapter links to the repos it describes; the repo's README is
always the last word on details.

The manual is in English only; on emkay.ai/manual, a browser can translate
it, and a visitor in another of Emkay's languages gets a short note saying so.
How the manual is written (and how emkay-voice writes docs in general) is in
the [design handbook](https://github.com/emkay-voice/design/blob/main/guide/docs.md).

`python tools/build.py` makes the web version in `site/`; GitHub Actions
builds and publishes it on every push to `main`.

## Questions and ideas

Ask, share an idea or show what you made in [Emkay Help](https://github.com/orgs/emkay-voice/discussions/categories/emkay-help) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/manual/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
Brand logos (IKEA, Philips Hue, Shelly, openHAB, Homey, Hubitat, Zigbee2MQTT,
LK IHC, Home Assistant, Music Assistant) are
their owners' trademarks, shown only to say what a plugin works with.
LEGO® is a trademark of the LEGO Group, which does not sponsor, authorise or endorse Emkay.
