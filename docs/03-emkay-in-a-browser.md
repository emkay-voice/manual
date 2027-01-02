# 3. Emkay in a browser

<img src="../images/icons/emkay.png" width="64" align="right">

## The idea

A web page today can do a surprising amount: run Python, use the microphone,
store files, run small AI models. Emkay puts all of that together into a
complete OpenVoiceOS that lives in one browser tab. No server thinks for it;
the tab *is* the assistant.

That is also its limits: a web page may only talk to sites that allow it, it
can't listen on the network, and it can't start programs. The rest of this
chapter is about how Emkay works within those limits.

## How it fits together

<img src="../images/diagrams/browser.svg" alt="The page with the face, microphone and speaker, menus and the control panel; and a Web Worker with Pyodide running ovos-core, ovos-gui, ovos-audio, PHAL plugins and the files" width="760">

- **The page** is what you see: the screen – the face and what skills show
  ([ovos-gui-web](https://github.com/emkay-voice/ovos-gui-web),
  [chapter 4](04-the-screen.md)) – the microphone and speaker, Emkay's own
  menus and the control panel.
- **A Web Worker** runs Python with [Pyodide](https://pyodide.org) (Python
  compiled to WebAssembly). In it run `ovos-core` with its pipeline and
  skills, `ovos-gui`, the audio side and the PHAL plugins – on the same bus as
  on any OVOS device.
- **Your files** – `~/.config` and `~/.local`, where OVOS keeps settings and
  installed skills – are kept in the browser's IndexedDB, so they survive a
  reload. The control panel's Backup page saves them to a file, in case the
  browser is cleared.

The first start downloads everything once (a couple of minutes on a PC,
longer on a phone). After that Emkay starts from the browser's cache.

## The defaults

A new Emkay starts like this, with no questions asked:

| | Default | Can be changed to |
|---|---|---|
| Language | the device's, if Emkay has it – else English | any of Emkay's thirteen |
| Wake word | *"Hey Emkay"* (openWakeWord) | *"Hey Mycroft"* and others |
| Hears with | **on the device**: Whisper (for Danish: the Røst model; a light model on small devices) | the browser's own recognition, OpenVoiceOS' servers, the house |
| Speaks with | **on the device**: OpenVoiceOS' phoonnx, as *Emkay* (Miro's voice) | *Emkayla* (Dii's voice), a free voice, the browser's own voices, OpenVoiceOS' servers, the house |
| Thinks | here on the device | Emkay Home, Home Assistant |
| Updates | skills installed in Emkay are kept up to date | off in the settings |

While a speech model downloads the first time, Emkay says so. It does not
silently send your voice to a server meanwhile – it only uses OpenVoiceOS'
servers if you choose them.

### Skills Emkay comes with

First the ordinary OpenVoiceOS skills that the installer puts on a device – time and
date, weather, alarms and timers, Wikipedia, volume, spelling, *go to sleep* and a few
small ones – minus the few that can't work in a browser, plus jokes, because
*"tell me a joke"* is one of the first things people try. They are listed in
[chapter 13](13-skills.md#also-in-emkay-skills-by-others).

Then Emkay's own choice, picked so that a new Emkay can do a lot **without a
server** – on a phone, offline too:

| | | What |
|---|---|---|
| <img src="../images/icons/ovos-skill-about-emkay.png" width="32" title="About Emkay"> <img src="../images/icons/ovos-skill-guardian.png" width="32" title="Guardian"> <img src="../images/icons/ovos-skill-store.png" width="32" title="Skill store"> <img src="../images/icons/ovos-skill-kiosk.png" width="32" title="Kiosk"> <img src="../images/icons/ovos-skill-my-devices.png" width="32" title="My devices"> <img src="../images/icons/ovos-skill-autovolume.png" width="32" title="Auto volume"> <img src="../images/icons/ovos-skill-inside-voice.png" width="32" title="Inside Voice"> <img src="../images/icons/ovos-audio-transformer-plugin-overheard-manners.png" width="32" title="Good manners"> | **[Emkay itself](13-skills.md#emkay-itself)** | who Emkay is (in place of ovos-skill-personal), what went out and *go offline*, the skill store, full screen, your other Emkays, auto volume and good manners about swearing overheard. |
| <img src="../images/icons/ovos-skill-calculator.png" width="32" title="Calculator"> <img src="../images/icons/ovos-skill-convert.png" width="32" title="Convert"> <img src="../images/icons/ovos-skill-geography.png" width="32" title="Geography"> <img src="../images/icons/ovos-skill-geometry.png" width="32" title="Geometry"> <img src="../images/icons/ovos-skill-wikidata.png" width="32" title="Wikidata"> <img src="../images/icons/ovos-skill-wiki-offline.png" width="32" title="Offline wiki"> <img src="../images/icons/ovos-skill-fallback-learn.png" width="32" title="Teach me"> | **[Knowing](13-skills.md#knowing-and-learning)** | calculator, unit converter, geography, geometry, short facts from Wikidata, the offline wiki – and *Teach me*, which remembers what nobody could answer, so you can teach Emkay the answer. |
| <img src="../images/icons/ovos-teacher-core.png" width="32" title="Teachers"> <img src="../images/icons/ovos-skill-exercise-coach.png" width="32" title="Exercise coach"> | **[Learning](12-learning.md)** | the teachers' shared library and the teacher pipeline, which knows **all** the teachers from a catalogue: ask *"teach me …"*, and Emkay offers to fetch the one that knows (it takes a moment, and needs the internet the first time). The teachers themselves are not built in yet – [chapter 12](12-learning.md). And the exercise coach. |
| <img src="../images/icons/ovos-skill-andersen-tales.png" width="32" title="Andersen"> <img src="../images/icons/ovos-skill-grimm-tales.png" width="32" title="Grimm"> <img src="../images/icons/ovos-skill-1001-nights.png" width="32" title="1001 Nights"> <img src="../images/icons/ovos-skill-documents.png" width="32" title="Documents"> <img src="../images/icons/ovos-skill-karaoke.png" width="32" title="Karaoke"> <img src="../images/icons/ovos-skill-jamband.png" width="32" title="Jam band"> <img src="../images/icons/ovos-phal-plugin-midi.png" width="32" title="MIDI synth"> | **[Reading and music](13-skills.md#reading-aloud)** | three fairy-tale readers and your own documents; internet radio, the news and your own music from a folder; karaoke and the jam band, with the MIDI synth they play on. With Home Assistant or Emkay Home, also Music Assistant and the house's music. |
| <img src="../images/icons/ovos-skill-ludo.png" width="32" title="Ludo"> <img src="../images/icons/ovos-skill-yatzy.png" width="32" title="Yatzy"> <img src="../images/icons/ovos-skill-drawing.png" width="32" title="Draw and guess"> <img src="../images/icons/ovos-adventure-plugin-emkay-in-space.png" width="32" title="Emkay in Space"> | **[Games](13-skills.md#games-and-adventures)** | Ludo and Yatzy with your own board and dice, Draw and Guess, and one adventure, *Emkay in Space*. The other games and adventures are in the store. |
| <img src="../images/icons/ovos-skill-home.png" width="32" title="Home"> <img src="../images/icons/ovos-skill-network-scanner.png" width="32" title="Network scanner"> <img src="../images/icons/ovos-skill-calendar.png" width="32" title="Calendar"> <img src="../images/icons/ovos-skill-lists.png" width="32" title="Lists"> <img src="../images/icons/ovos-skill-schedule.png" width="32" title="Schedules"> <img src="../images/icons/ovos-skill-hygge.png" width="32" title="Hygge"> | **[Home and everyday](13-skills.md#home-and-everyday)** | lights and heat, *who is home?* (that one needs [Emkay Home](08-emkay-home.md)), the calendar, lists and schedules, and hygge on the screen when nothing else is going on (not on small devices). |

The exact list, with a line on why each one is there, is in
[`requirements/browser.txt`](https://github.com/emkay-voice/emkay/blob/main/requirements/browser.txt).
In [chapter 13](13-skills.md) the skills that come with Emkay are marked ★.

Left out because a browser can't do them: DuckDuckGo and Wolfram Alpha (their
servers don't allow web pages), speedtest, IP address, audio recording, dictation
and diagnostics, and a couple that wait for parts of a device a browser hasn't got.
Wikidata and the offline wiki fill most of the gap. Anything left out can still be
installed from the control panel – it just won't do much here.

#### Not on from the start: the terminal

<img src="../images/icons/terminal.png" width="40" align="right">

For those who love a shell, Emkay has **Emkay Terminal**: a black window where you
type commands into the very Emkay that is running – look at its files, follow the
log, change a setting, edit a skill, or ask `xray` what happened with a question.
It is the last step on Emkay Dev's ladder, after Blocks and Code
([chapter 15](15-making-skills.md)).

It does **not** come turned on, it is not offered on phones, and it sits behind the
settings lock: you turn it on in *About Emkay → Terminal*. Everything about it –
getting in, the commands and how it works – is in [chapter 16](16-terminal.md).

## How the browser differs from a device

Emkay works around the browser only where it has to. The most important places:

| The browser … | So Emkay … |
|---|---|
| can't start threads in Python | runs timers and waits on the browser's event loop; with *JSPI* (newer browsers) a skill can still wait for an answer – "for when?", quizzes, *stop* |
| has no native libraries | uses small pure-Python stand-ins (e.g. for `rapidfuzz`, `tokenizers`), checked against the real ones |
| would take minutes to train intents | trains them in GitHub Actions, one job per language; the device loads the result |
| can't play `http://` streams from an https page | plays music in an `<audio>` element; stations without https say so and OCP tries the next |
| has no hardware plugin | gets [ovos-phal-plugin-browser](14-plugins.md#the-device): volume, location, power, sensors, camera, kiosk, local only – answered exactly as a device's plugins answer |
| can't listen on a port | runs the control panel *inside* the worker, with a Service Worker as its network |
| can't run `pip` | installs pure-Python wheels from PyPI into `~/.local`, through ovos-core's own installer |
| may only fetch from sites that allow it (CORS) | prefers sources that do – Wikisource for fairy tales, Wikidata for facts |

The full list, with the reasons, is in the
[emkay README](https://github.com/emkay-voice/emkay#how-the-browser-differs-from-a-device).

## Hearing and speaking

- **The wake word** runs in a worker of its own (onnxruntime-web). It is OVOS'
  own setting – `listener.wake_word` and `hotwords` in `mycroft.conf` – so the
  control panel changes it as on any device. *"Hey Emkay"* was trained with
  openWakeWord ([hey-emkay-wakeword](https://github.com/emkay-voice/hey-emkay-wakeword)).
- **Speech to text** is whatever STT plugin OVOS is set to. Emkay's are
  [Whisper in the browser](14-plugins.md#speech), with a model per language
  ([stt-models](https://github.com/emkay-voice/stt-models) – Danish uses the
  national Røst model), or the browser's own recognition.
- **Speaking** goes through ovos-audio's own steps: dialog transformers, the
  TTS plugin, TTS transformers – then the page plays the sound, moves the
  face's mouth and writes the words in a speech bubble.
- **The voice** is OpenVoiceOS' own TTS, [phoonnx](https://github.com/TigreGotico/phoonnx),
  the same as on an OpenVoiceOS device. *Emkay* is Miro, one man in every
  language, and *Emkayla* is Dii, where she has the language. Choose in
  *Setup* → *Emkay's voice and ears*. The first time, the voice downloads
  (about 64 MB), and the page says so while it opens.

### The voices' licences

A voice is trained on someone's recordings, and it has a licence of its own,
apart from Emkay's code. Emkay shows it next to the voice in *Setup* →
*Emkay's voice and ears*, and on the house page for the house's voice.

| Voice | Languages | Licence | What it means |
|---|---|---|---|
| Miro (*Emkay*) | 13 of Emkay's 14, not Norwegian | CC BY-NC-ND 4.0 | Free for private use, and for schools and clubs that don't charge. Anyone who charges for it, or sells it, asks [TigreGotico](https://huggingface.co/OpenVoiceOS), who made it, first – for a small fee. |
| Dii (*Emkayla*) | English, German, Spanish, Italian, Dutch, Portuguese, Basque | CC BY-NC-ND 4.0 | The same as Miro. |
| The free voices | all 14 | mostly CC0; French (Pierre) CC BY-SA 4.0, Italian (Giorgio) and Basque (Antton) CC BY 4.0, Catalan (Pau) Apache-2.0, Galician (Brais) MIT | Anyone may use them, a business too. |

That is how TigreGotico has explained the licence for Emkay: a teacher in a class, or a club that doesn't take money, needs to ask nobody.

Norwegian has no Miro yet, so a free voice (talesyntese, CC0) speaks there.
Each voice's own page on Hugging Face has the last word. The part of phoonnx
that turns letters into sounds (espyak, espeak in Python) is GPL-3.0.
- **Microphone and speaker** can be chosen in Emkay's menu and in the control panel.

## Installing skills

Skills install the OVOS way – from the control panel's Skills page, or from
the [store](https://store.emkay.ai) (which hands the package to your Emkay
and opens the panel at it). Emkay fetches pure-Python wheels from PyPI and
SkillManager loads the skill at once. Half a minute after every start Emkay
looks for newer releases of what was installed, and installs them.

## Languages

Emkay ships the twelve OVOS languages with at least 80 % of the skills
translated, and Swedish, machine translated. A phone downloads only what its language needs. Emkay's own few
words (start screen, menus) are in [`locale/`](https://github.com/emkay-voice/emkay/tree/main/locale),
one `.dialog` file per text, laid out like a skill so OVOS' translation tools
can read them.

## Versions

[app.emkay.ai](https://app.emkay.ai) is always the newest build of `main`.
*About Emkay* shows which one (`Emkay 0.1.0 · build 123 · abc1234`). Every
build is also published as one download, the release `site`, which is how
[Emkay Home](08-emkay-home.md) serves Emkay from the house.

Emkay runs OVOS' **alpha** channel, on purpose: Emkay helps test what comes next.

You don't have to take the newest. [app.emkay.ai/boot](https://app.emkay.ai/boot/)
lets you choose the newest **stable** release or one of a few earlier builds
instead, try a test build of a change that isn't in Emkay yet, or start in
**safe mode** – without your skills, on default settings. Bookmark it: it is
the way in when Emkay won't start. More in
[chapter 5](05-menus.md#when-something-goes-wrong-versions-and-safe-mode).

## Different screens

Emkay fills whatever window it gets. For a screen that is Emkay's alone – a
tablet on the wall, a phone by the bed, a Raspberry Pi with a screen –
[emkay-kiosk](https://github.com/emkay-voice/emkay-kiosk) has a guide per
system (iOS, Android, Windows, Linux), and the
[Emkay Capsule](https://github.com/emkay-voice/emkay-capsule) is a 3D-printable
stand that makes a phone look like the round Mark II concept.

On a device of its own – a **Raspberry Pi** you put together, or a **Mycroft
Mark II** – Emkay can also run on the device itself, hearing and speaking there, from an image you write to a USB
stick or SD card ([chapter 18](18-on-a-device.md)).

Repos: [emkay](https://github.com/emkay-voice/emkay) ·
[ovos-gui-web](https://github.com/emkay-voice/ovos-gui-web) ·
[emkay-kiosk](https://github.com/emkay-voice/emkay-kiosk) ·
[emkay-capsule](https://github.com/emkay-voice/emkay-capsule) ·
[hey-emkay-wakeword](https://github.com/emkay-voice/hey-emkay-wakeword) ·
[stt-models](https://github.com/emkay-voice/stt-models)
