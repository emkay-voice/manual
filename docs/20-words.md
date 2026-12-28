# 20. Words

A small dictionary of the words this manual uses.

| Word | Means |
|---|---|
| **Emkay** | OpenVoiceOS in a browser, with the Mark II face. Also: one device running it – "the kitchen Emkay". |
| **Emkay Home**, **the house** | the house's own OpenVoiceOS, on an always-on machine ([chapter 8](08-emkay-home.md)) |
| **My Emkay** | one person's Emkays as one assistant, synced ([chapter 7](07-together.md)) |
| **Emkay Dev** | making skills: **Emkay Blocks** (blocks) and **Emkay Code** (VS Code) ([chapter 15](15-making-skills.md)) |
| **emkay-voice** | the GitHub organisation, and the author of every Emkay skill and plugin |
| **OpenVoiceOS**, **OVOS** | the open voice assistant Emkay is built on – Mycroft's successor |
| **Mycroft** | the open voice assistant OVOS grew out of; the Mark 1 and Mark II were its devices |
| **the bus**, **message bus** | where all parts of OVOS talk, in small messages ([chapter 2](02-openvoiceos.md)) |
| **a message** | a type (`ovos.home.set`) and some data; a question is answered on `<type>.response` |
| **a contract** | a set of messages and what they mean – anything that answers them can take part |
| **skill** | a package that does one thing for you: tells the time, reads a story |
| **intent** | a kind of sentence a skill understands |
| **pipeline** | the order OVOS asks in: who should answer this? |
| **common query** | questions anyone could answer; the best answer wins |
| **fallback** | what answers when nobody understood |
| **OCP** | OVOS Common Play – playing music, radio, podcasts |
| **media provider** | a plugin that finds things to play |
| **TV provider**, **radio provider** | a plugin with one source's channels or stations, and what is on them ([chapter 13](13-skills.md#radio-and-television)) |
| **reading provider** | a skill that finds texts to read aloud, for the common reading pipeline |
| **plugin** | changes how OVOS itself works |
| **PHAL plugin** | does the part that depends on the device – volume, sensors, the home |
| **STT** / **TTS** | speech to text (hearing) / text to speech (speaking) |
| **wake word** | *"Hey Emkay"* |
| **audio transformer** | a plugin that listens to the sound before it becomes text |
| **persona** | an answer engine, often a language model, that OVOS can ask |
| **HiveMind** | lets a device use an OVOS elsewhere as its brain |
| **satellite** | a device whose thinking is done by the house – on Emkay's own devices a *speaker* |
| **where Emkay thinks**, **brain** | here, with the house, or with Home Assistant ([chapter 18](18-on-a-device.md#where-emkay-thinks)) |
| **display** | a device that thinks with the house or Home Assistant and keeps its own skills: the screensaver, the house's buttons, the clock |
| **speaker** | a device that thinks with the house or Home Assistant and is only ears, mouth and face |
| **Emkay Assist** | a speaker with Home Assistant: Home Assistant's Assist hears and speaks, with Emkay's face |
| **ESPHome** | how a device talks to Home Assistant; every Emkay is an ESPHome device there, with no integration to install |
| **peers** | sharing and lending between devices that each think for themselves ([chapter 9](09-sharing-and-lending.md)) |
| **lend / borrow** | one device lets another use a namespace of messages – the home, music, the calendar |
| **offer** | what a device lends: a namespace, its messages, and who may do what |
| **read / control / admin** | *may ask* / *may control* / *the house itself only* |
| **the home** | the lights, heat and so on, from every brand, in one ([chapter 10](10-the-home.md)) |
| **brand** | a plugin for one kind of smart-home hardware or hub: IKEA, Hue, Shelly, openHAB, Homey, Hubitat, Zigbee2MQTT, LK IHC, Home Assistant |
| **Guardian** | the privacy skill ([chapter 11](11-privacy.md)) |
| **local only** | offline: nothing you say leaves the device |
| **the network log** | every request a device makes – never what was said |
| **the screen** | the face and what skills show – ovos-gui-web ([chapter 4](04-the-screen.md)) |
| **badge** | the face made small in the corner, while a page fills the screen |
| **speech bubble** | what Emkay says, written in a bubble pointing at the face |
| **template** | one of OVOS' ready-made screen pages – text, a picture, a list, a question |
| **GUI-1** | OpenVoiceOS' newer protocol for screens: a page is a template and its data |
| **face pack** | a face described as data (`ovos-face/1`): which eyes, which mouth, where, the colours |
| **expression** | a face the face makes – happy, proud, surprised – asked for with `ovos.face.expression` |
| **control panel** | OVOS' settings page ([chapter 6](06-control-panel.md)) |
| **`controlpanel.json`** | a page for the control panel, described as data |
| **`settingsmeta.json`** | a skill's settings, shown as a form |
| **`mycroft.conf`** | OVOS' configuration file |
| **Pyodide** | Python in the browser – what Emkay runs on |
| **JSPI** | a newer browser feature that lets Python wait without blocking the page |
| **the store** | store.emkay.ai – skills that work in Emkay |
| **Klondike** | ovos-klondike-mercantile – finds OVOS skills on GitHub; feeds the store |
| **the house page** | Emkay Home's own front page |
| **QR code** | how devices join anything: My Emkay, the house, Emkay Home – never a link in a mail |
| **/boot** | [app.emkay.ai/boot](https://app.emkay.ai/boot/) – choose a version, try a test build, or start in safe mode ([chapter 5](05-menus.md#when-something-goes-wrong-versions-and-safe-mode)) |
| **safe mode** | Emkay without the skills you installed, on default settings, saving nothing – for when a skill gets in the way |
| **profile** | a ready-made Emkay in a small file – one link starts it ([chapter 17](17-profiles.md)); *Emkay Light* is the built-in profile for small devices |
