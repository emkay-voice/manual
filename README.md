# <img src='images/icons/emkay.png' width='50' height='50' style='vertical-align:bottom'/> The Emkay family – a manual

What Emkay is, how the parts fit together, and what every skill and plugin
in [emkay-voice](https://github.com/emkay-voice) does. It is a technical
manual written to be read from the start: every chapter first tells **what the
idea is**, and only then **how it works**. You don't need to be a developer
to follow it. You need to be curious.

Read it on **[emkay.ai/manual](https://emkay.ai/manual/)** or right here on GitHub.

<img src="images/diagrams/family.svg" alt="The Emkay family: Emkay, Emkay Home, My Emkay, the store, Emkay Dev, kiosk and capsule, and emkay-voice's skills and plugins – all built on OpenVoiceOS" width="760">

## Contents

**The idea**

- 1. [What Emkay is](docs/01-the-idea.md) – the idea, the name, the principles, the family
- 2. [OpenVoiceOS in ten minutes](docs/02-openvoiceos.md) – the bus, skills, plugins and the pipeline, explained gently

**Emkay**

- 3. [Emkay in a browser](docs/03-emkay-in-a-browser.md) – how a whole assistant runs in a web page
- 4. [Emkay's menus](docs/04-menus.md) – the corners, ⚙, Hears, Speaks and Thinks; versions and safe mode at /boot
- 5. [The control panel](docs/05-control-panel.md) – where everything else is set

**Several Emkays**

- 6. [Emkays together](docs/06-together.md) – three ways, and My Emkay
- 7. [Emkay Home](docs/07-emkay-home.md) – the house's own OpenVoiceOS
- 8. [Sharing and lending](docs/08-sharing-and-lending.md) – peers: borrowing what a browser can't do
- 9. [The home](docs/09-the-home.md) – lights and heat from every brand, in one home

**Trust**

- 10. [Privacy you can check](docs/10-privacy.md) – Guardian, the network log and local only

**Learning**

- 11. [Learning with Emkay](docs/11-learning.md) – the teachers: school subjects, talks about me and others, safe and calm

**Reference**

- 12. [The skills](docs/12-skills.md) – every skill, with its icon
- 13. [The plugins](docs/13-plugins.md) – every plugin, with its icon
- 14. [Making skills](docs/14-making-skills.md) – Emkay Dev, Blocks, Code, the store and the house rules
- 15. [Emkay Terminal](docs/15-terminal.md) – a shell into Emkay, for those who love one
- 16. [Ready-made profiles](docs/16-profiles.md) – one link for a tester, a class or a reception
- 17. [Emkay on a Mark II or a Raspberry Pi](docs/17-on-a-device.md) – an image for the USB stick: the device itself is the Emkay
- 18. [Words](docs/18-words.md) – a small dictionary
- 19. [Thanks](docs/19-thanks.md) – to Mycroft, OpenVoiceOS and everything Emkay stands on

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
