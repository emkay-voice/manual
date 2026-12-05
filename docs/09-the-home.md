# 9. The home

<img src="../images/icons/ovos-PHAL-plugin-home.png" width="64" align="right">

## The idea

*"Turn off the light in the kitchen."* It should work whatever lamps you
bought – IKEA, Philips Hue, Shelly behind the switches, or all of them – and
**everything stays in the house**: no cloud, no account.

So the home is **one home** with many brands behind it, and one contract on
the bus that skills, the control panel and the screen all use:

```
 skill ───────┐                                  ┌── IKEA DIRIGERA
 panel ───────┤                                  ├── Philips Hue
 screen ──────┼── ovos.home.* ── the manager ────┼── Shelly
 other Emkays ┘                (ovos-PHAL-       └── Home Assistant …
                                plugin-home)        (one brand plugin each)
```

> **This is not a new Home Assistant.** It is the simple way to control your
> home by voice: rooms, lights, heat, blinds, what's happening. No dashboards,
> no history, no automations in the manager. Automations you make yourself, as
> a small skill in Emkay Blocks. Whoever wants more uses Home Assistant – which
> is simply one more brand here.

## What you can do

- **Say it your way.** *"the lamp over the table"*, *"køkkenet"*, *"standerlampen"* –
  matched against names and aliases, the room the Emkay stands in first. When
  two are close, Emkay asks instead of guessing.
- **Set things** on a device, a room or the whole house, also relatively: *"turn it down"*.
- **Scenes** from the brands.
- **Hear what happens.** Water and smoke are always said, on every Emkay.
  Other events (a door, a button) only when turned on – and never on an Emkay
  set to stay quiet.
- **Rooms merge by themselves.** IKEA's "Stue" and Hue's "Stue" become one room.
  Brands without rooms (Shelly) get theirs from you.
- **Each Emkay has a room**, so *"turn off the light"* means the room it stands in.

Heat and thermostats are in; locks are deliberately out.

## Where the home lives

| Where | How |
|---|---|
| **Emkay Home** | runs the manager with every brand; **Home** in its control panel finds and pairs hubs (press the button on the hub) |
| **An Emkay that shares with the house** | borrows the house's home with peers ([chapter 8](08-sharing-and-lending.md)) – the home skill doesn't notice |
| **Any OVOS device** | install `ovos-PHAL-plugin-home` and the brands you need |

In the control panel, the **Home** page lists every device by room with an
on/off button, lets you rename and move devices, place each OVOS device in a
room, and choose which events are said.

## The brands

| | Brand | Talks to | Repo |
|---|---|---|---|
| <img src="../images/icons/ovos-home-plugin-dirigera.png" width="40"> | IKEA DIRIGERA | the hub, on the LAN – needs no internet | [ovos-home-plugin-dirigera](https://github.com/emkay-voice/ovos-home-plugin-dirigera) |
| <img src="../images/icons/ovos-home-plugin-hue.png" width="40"> | Philips Hue | the bridge's local API, found by mDNS, not Philips' cloud | [ovos-home-plugin-hue](https://github.com/emkay-voice/ovos-home-plugin-hue) |
| <img src="../images/icons/ovos-home-plugin-shelly.png" width="40"> | Shelly | each Shelly on the LAN, no hub, no cloud | [ovos-home-plugin-shelly](https://github.com/emkay-voice/ovos-home-plugin-shelly) |
| <img src="../images/icons/ovos-home-plugin-homeassistant.png" width="40"> | Home Assistant | exactly what Home Assistant exposes to voice assistants, its areas as rooms | [ovos-home-plugin-homeassistant](https://github.com/emkay-voice/ovos-home-plugin-homeassistant) |
| <img src="../images/icons/ovos-home-plugin-demo.png" width="40"> | A demo house | a whole house that isn't there – for tests, the panel and Emkay Dev | [ovos-home-plugin-demo](https://github.com/emkay-voice/ovos-home-plugin-demo) |

Brands use the brand's own logo – that is where people look for "the IKEA
one". Each brand is built on an existing library (often Home Assistant's own),
so a new brand is a small job. Matter is the later, general route.

## The contract

All messages, fields and units are in
[SPEC.md](https://github.com/emkay-voice/ovos-PHAL-plugin-home/blob/main/SPEC.md).
The short version, by who may use them:

| Group | Messages |
|---|---|
| **read** (*may ask*) | `ovos.home.get`, `ovos.home.find`, `ovos.home.device.get`, `ovos.home.room.get`, `ovos.home.changed`, `ovos.home.event`, `ovos.home.updated` |
| **control** (*may control*) | `ovos.home.set`, `ovos.home.scene.activate` |
| **admin** (the house itself only) | `ovos.home.brand.*`, `ovos.home.*.update` |

A device id is `<brand>:<the brand's own id>`, e.g. `hue:7d8e…`; rooms the
manager makes are `home:<name>`. A brand is a Python class found through the
entry point group `opm.home`.

## Home Assistant

Home Assistant fits in several ways – pick what suits you:

| | What | Repo |
|---|---|---|
| <img src="../images/icons/ovos-home-plugin-homeassistant.png" width="40"> | **A brand in the home** – Home Assistant's devices next to IKEA's and Hue's | [ovos-home-plugin-homeassistant](https://github.com/emkay-voice/ovos-home-plugin-homeassistant) |
| <img src="../images/icons/ovos-assist-pipeline-plugin.png" width="40"> | **Assist answers** – what Home Assistant's Assist recognizes (*"close the blinds"*) goes to Home Assistant; everything else stays with OVOS. A step in the pipeline, before common query, so a question like *"is the heating on in the bedroom?"* isn't grabbed by Wikipedia | [ovos-assist-pipeline-plugin](https://github.com/emkay-voice/ovos-assist-pipeline-plugin) |
| <img src="../images/icons/ovos-phal-plugin-ha-link.png" width="40"> | **The link** – the device shows up in Home Assistant with the [OpenVoiceOS integration](https://github.com/emkay-voice/ha-ovos-integration): volume, listening on/off, say, its control-panel settings; automations can use it | [ovos-phal-plugin-ha-link](https://github.com/emkay-voice/ovos-phal-plugin-ha-link) |
| <img src="../images/icons/ha-ovos-integration.png" width="40"> | **The Home Assistant side** – the OpenVoiceOS integration, installed with HACS: each OVOS is a device, with its control-panel and skill settings as entities, its network log, and – for Emkay – an Assist satellite. Works for any OpenVoiceOS | [ha-ovos-integration](https://github.com/emkay-voice/ha-ovos-integration) |
| <img src="../images/icons/ovos-media-provider-ha-music.png" width="40"> | **Music Assistant** through Home Assistant – *"play Kim Larsen in the living room"*, nothing to set up | [ovos-media-provider-ha-music](https://github.com/emkay-voice/ovos-media-provider-ha-music) |

In Emkay, the Home Assistant connection is **one place with one login**, tied
to *Where should Emkay think?* – not a menu of its own. With Emkay Home, the
house logs in once for all its Emkays. When the house lends its home, Emkay's
own Home Assistant link is turned off, so nothing is said twice. (The menu
never claims the house uses Home Assistant – it may not.)

Home Assistant's own OVOS skills aren't in the Emkay store: Emkay reaches
Home Assistant through these instead.

## Making your own automations

Emkay Blocks has home blocks: *when in the home a door opens*, *turn the
kitchen off*, *when the humidity of the bathroom goes above 70*. A small
automation is a small skill – and opened from Emkay Home, Blocks knows the
house's real names. See [chapter 13](13-making-skills.md).
