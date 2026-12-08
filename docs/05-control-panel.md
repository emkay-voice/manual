# 5. The control panel

## The idea

Emkay doesn't have its own settings app. It uses OpenVoiceOS' own
[control panel](https://github.com/OpenVoiceOS/ovos-control-panel) – the same
one any OVOS device has – set up for Emkay through configuration. Two good
things come of that: Emkay users learn the real OVOS, and everything made for
the panel (pages, descriptions, translations) helps every OVOS, not only Emkay.

Emkay is the panel's **test of being a distribution**: can a distribution give
the panel its own look, its own store and its own setup guide, and hide what
doesn't apply – without changing the panel's code? One rule follows:

> Nothing in the control panel may be Emkay-specific. It is plain OVOS, set up
> for Emkay (or anything else) through configuration.

## Where to find it

- In **Emkay**: ⚙ → **Control panel**. It runs inside Emkay itself, so it is
  only reachable on that device.
- In **Emkay Home**: the house page → **Control panel** (port 8500 on the
  house), behind the house page's one password.

## What it does

The panel's menu is grouped, with the everyday things on top and the rest
folded away:

| Group | For example |
|---|---|
| Everyday | Voice (wake word, STT, TTS), language and location, **Skills**, the exercise coach, the house, My devices |
| Library, Music | documents, books, podcasts, local music |
| Advanced | the pipeline, plugins one by one, the message bus, logs, backups |

Every skill and plugin is on **one Skills page**, each with its settings.

## How Emkay sets it up

All in `mycroft.conf`, the way any distribution would (see
[`boot.py`](https://github.com/emkay-voice/emkay/blob/main/py/emkay_mobile/boot.py)):

```json
{"webui": {
   "branding": {"name": "Emkay", "logo": "…", "colors_dark": {"…": "…"}},
   "release_channel": "alpha",
   "pypi_index": "https://store.emkay.ai/simple/"}}
```

- **branding** – Emkay's name, logo and colours.
- **release_channel** – the panel follows OVOS' release lists for that channel.
- **pypi_index** – the panel's Skills page searches the Emkay store's package
  index (only what works) instead of all of PyPI. Any OVOS device can do the same.
- Pages for hardware a browser doesn't have (Wi-Fi, the Mark 1 faceplate, …)
  are left out of Emkay's menu.

### The code

The panel can have an access **token**. Emkay keeps the panel's normal flow:
you set one yourself, and from then on Emkay's own settings ask for it too
(see [chapter 4](04-menus.md#one-code-for-everything)).

## Pages from skills and plugins

A skill or plugin can bring its own page to the panel. There are two ways,
and the design handbook says which to use
([control panel](https://github.com/emkay-voice/design/blob/main/guide/control-panel.md)):

| | Use it when | What it is |
|---|---|---|
| `settingsmeta.json` | the skill just has a few settings | a form, shown on the Skills page |
| `controlpanel.json` | the skill benefits from its own page | a page described **as data**: texts, status, lists, actions, forms – the panel draws it |

A `controlpanel.json` page talks to its skill over the bus. A shortened
example from the exercise coach:

```json
{
 "controlpanel": 1,
 "id": "exercise-coach",
 "title": "coach.title",
 "group": "everyday",
 "icon": "controlpanel.svg",
 "bus": "ovos.exercise_coach.",
 "blocks": [
  {"type": "text", "text": "coach.intro"},
  {"type": "status", "query": "ovos.exercise_coach.stats", "rows": [
     {"label": "coach.week.count", "value": "{week_count}"}]},
  {"type": "list", "query": "ovos.exercise_coach.routines",
   "actions": [{"label": "coach.start", "send": "ovos.exercise_coach.start"}]},
  {"type": "form", "save": {"settings": true}, "fields": [
     {"name": "level", "type": "select", "default": "normal"}]}
 ]
}
```

The words (`coach.title` …) are keys, translated in `locale/<lang>/controlpanel.json`.
Because the page is data, not HTML, another control panel – say, one in Home
Assistant – could draw it too.

Rules worth knowing:

- Panel pages always come with translations; a missing language falls back to English.
- The page's icon is the skill's icon.
- A plugin can use `controlpanel.json` to write its own section of `mycroft.conf`.
- For rich pages there are also Python **panel extensions** (the Mark 1 editors
  are one: `ovos-control-panel-mark1`).

## Pages emkay-voice brings

<img src="../images/icons/ovos-skill-exercise-coach.png" width="40" title="Exercise coach"> <img src="../images/icons/ovos-PHAL-plugin-peers.png" width="40" title="The house (peers)"> <img src="../images/icons/ovos-PHAL-plugin-home.png" width="40" title="Home"> <img src="../images/icons/ovos-PHAL-plugin-sync.png" width="40" title="My devices"> <img src="../images/icons/ovos-PHAL-plugin-calendar.png" width="40" title="Calendar"> <img src="../images/icons/ovos-PHAL-plugin-netpolicy.png" width="40" title="Privacy / network"> <img src="../images/icons/ovos-phal-plugin-browser.png" width="40" title="Browser device"> <img src="../images/icons/ovos-phal-plugin-midi.png" width="40" title="MIDI"> <img src="../images/icons/ovos-skill-documents.png" width="40" title="Documents">

The exercise coach, dance and music teachers, **The house** (peers), **Home**
(the home and its brands), **My devices** (sync), the calendar, the network
policy, the browser device (sensors, camera), MIDI and more. Each is described
with its skill or plugin in chapters [12](12-skills.md) and [13](13-plugins.md).
