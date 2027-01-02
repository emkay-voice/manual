# 21. Thanks

Emkay is a thin layer on a very large amount of other people's work. This
page says thank you to it – the projects first, and people where they made a
piece Emkay uses every day.

It is built from what Emkay actually uses: the requirements, the License and
Credits sections of the repos, and the sources the skills read from. When a
repo starts using something new, it is added here. **Have we forgotten
someone? Please say so** in [the Discussions](https://github.com/emkay-voice/emkay/discussions).

## Where it all began: Mycroft

<img src="../images/icons/ovos-skill-about-emkay.png" width="56" align="right">

[Mycroft AI](https://mycroft.ai) and its community showed that an open
voice assistant you own is possible. The Mark 1, the Mark II and its
Kickstarter face, Precise, the first skills and years of community work are
where Emkay comes from – even its name is the Mark 1 and Mark II said out
loud. Thank you to everyone who built, backed, tested and translated Mycroft.

## The ground Emkay stands on: OpenVoiceOS

[OpenVoiceOS](https://openvoiceos.org) carried Mycroft on and made it what
Emkay is: the core, the pipeline, the plugins, the control panel, the
installer and the skills Emkay ships with. Thank you to its maintainers, its
translators in [ovos-localize](https://github.com/OpenVoiceOS/ovos-localize)
and everyone who answers questions in its Matrix rooms.

## The face: visage

Emkay's face owes a lot to [ovos-gui-visage](https://github.com/OscillateLabsLLC/ovos-gui-visage)
by Mike Gray / [Oscillate Labs](https://github.com/OscillateLabsLLC). Visage
was Emkay's face from the start, and it showed what a voice assistant's face
can be: eyes that look and blink, a mouth that follows the voice, and faces
that are simple to change. Thank you, Mike.

Emkay now has a face of its own, drawn by [ovos-gui-web](04-the-screen.md) –
inspired by visage and grown out of it, but its own: the Emkay icon brought
to life, with its own expressions, and made to make room for what Emkay
shows. Visage lives on as its own project, and its faces can still be used
as a face pack.

## Pieces Emkay could not do without

Two more pieces, and the people behind them:

| | |
|---|---|
| **HiveMind**, [HiveMind-js](https://github.com/JarbasHiveMind/HiveMind-js) and [precise-onnx-js](https://github.com/TigreGotico/precise-onnx-js) – satellites and *"Hey Mycroft"* in the browser | Jarbas / [TigreGotico](https://github.com/TigreGotico) |
| **[ovos-docker](https://github.com/OpenVoiceOS/ovos-docker)** and **[ovos-installer](https://github.com/OpenVoiceOS/ovos-installer)** – what Emkay Home is built on, and the defaults Emkay copies | goldyfruit |

## What runs in the browser

| | |
|---|---|
| [Pyodide](https://pyodide.org) | Python in the browser – without it, no Emkay |
| [onnxruntime-web](https://onnxruntime.ai) and [transformers.js](https://github.com/huggingface/transformers.js) | the small AI models on the device |
| [Whisper](https://github.com/openai/whisper) | hearing, on the device |
| [Røst](https://huggingface.co/CoRal-project) from the CoRal project | hearing Danish |
| [phoonnx](https://github.com/TigreGotico/phoonnx) by TigreGotico, with espyak | speaking, on the device and in the house |
| Miro and Dii, OpenVoiceOS' voices by TigreGotico | Emkay's and Emkayla's voices, CC BY-NC-ND 4.0 ([the voices' licences](03-emkay-in-a-browser.md#the-voices-licences)) |
| [Piper](https://github.com/rhasspy/piper) by Michael Hansen, with piper-wasm and [espeak-ng](https://github.com/espeak-ng/espeak-ng), and the people who recorded its free voices | the free voices, and speaking on a phone whose brain is a house |
| [openWakeWord](https://github.com/dscripka/openWakeWord) by David Scripka | *"Hey Emkay"* |
| [OpenCV](https://opencv.org)'s YuNet | *someone is there*, from the camera |
| [Blockly](https://developers.google.com/blockly) | Emkay Blocks |
| [@noble](https://paulmillr.com/noble/) by Paul Miller | the cryptography for HiveMind 5 |
| [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) by Kazuhiko Arase | every QR code |
| [FluidSynth](https://www.fluidsynth.org) and the FluidR3 SoundFont | the music |
| [Bravura](https://github.com/steinbergmedia/bravura) by Steinberg | the music teacher's notes |
| [VS Code](https://vscode.dev) and [Open VSX](https://open-vsx.org) | Emkay Code |

## The house

| | |
|---|---|
| [Home Assistant](https://www.home-assistant.io) and the Open Home Foundation | the home, Assist, and [brands](https://github.com/home-assistant/brands) – and its libraries [aiohue](https://github.com/home-assistant-libs/aiohue) and [aioshelly](https://github.com/home-assistant-libs/aioshelly), which the Hue and Shelly plugins are built on |
| [openHAB](https://www.openhab.org), [Zigbee2MQTT](https://www.zigbee2mqtt.io), Athom's [Homey](https://homey.app) and [Hubitat](https://hubitat.com) | open, documented local APIs a brand can be built on |
| [ihcsdk](https://github.com/dingusdk/PythonIhcSdk) and Home Assistant's IHC integration | talking to LK IHC, and which LK product is what |
| [aiomqtt](https://github.com/empicano/aiomqtt) | the MQTT broker, for Zigbee2MQTT |
| [Music Assistant](https://www.music-assistant.io) | music in every room |
| Mycroft's Common IoT Framework and [ovos-PHAL-plugin-commonIOT](https://github.com/OVOSHatchery/ovos-PHAL-plugin-commonIOT) | one home for a voice assistant – they were here first |
| [Caddy](https://caddyserver.com) and [Docker](https://www.docker.com) | Emkay Home's address and its parts |
| NVIDIA's Danish Parakeet and [ovos-stt-plugin-onnx-asr](https://github.com/OpenVoiceOS/ovos-stt-plugin-onnx-asr) | the house hearing Danish |

## Stories and facts

The reading and knowing skills read what volunteers have written,
transcribed and proofread:

[Wikisource](https://wikisource.org) ·
[Project Gutenberg](https://www.gutenberg.org) ·
[Wikipedia](https://www.wikipedia.org) and [Wikidata](https://www.wikidata.org) ·
[OpenStreetMap](https://www.openstreetmap.org) ·
[Standard Ebooks](https://standardebooks.org) ·
[365tomorrows](https://365tomorrows.com) and its authors ·
[arXiv](https://arxiv.org) ·
[mledoze/countries](https://github.com/mledoze/countries) ·
[Natural Earth](https://www.naturalearthdata.com) ·
[Rebrickable](https://rebrickable.com) ·
[radio-browser.info](https://www.radio-browser.info) ·
[NASA](https://www.nasa.gov)

## And everyone else

The people above are a few of many. The rest are in each project's own list
of contributors – for example [OpenVoiceOS'](https://github.com/OpenVoiceOS)
repositories, each with its *Contributors* page – and in the commit history
of everything Emkay uses. Thank you, all of you.
