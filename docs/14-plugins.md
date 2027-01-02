# 14. The plugins

Plugins give OpenVoiceOS its ears, voice and hands ([chapter 2](02-openvoiceos.md#plugins)).
Everything here is an ordinary OVOS plugin in its own repo, made for Emkay and usable on any OVOS
(the browser ones only make sense in a browser). The README of each repo has the details: its messages, settings and how to install it.

In Emkay most of them are already there. On another OVOS, `pip install` the package and restart OVOS' services.

## The device

**PHAL plugins** do the part that depends on the device. Skills send messages; these answer them. Each answers the same messages as the plugin a normal OVOS device uses, so skills don't notice the difference.

| | Plugin | What it does |
|---|---|---|
| <img src="../images/icons/ovos-phal-plugin-browser.png" width="44"> | **[ovos-phal-plugin-browser](https://github.com/emkay-voice/ovos-phal-plugin-browser)** | The hardware of a **browser tab**: volume, location (from the browser's geolocation), power and restart, connectivity, sensors (battery, light, motion, how the device lies …), the camera and *someone is there*, MIDI keyboards, kiosk (full screen, keep awake, install), local only, choosing microphone and speaker, and getting your attention when Emkay is behind other windows. Every sensor is off until turned on. |
| <img src="../images/icons/ovos-phal-plugin-midi.png" width="44"> | **[ovos-phal-plugin-midi](https://github.com/emkay-voice/ovos-phal-plugin-midi)** | A **MIDI instrument on the bus**: skills send notes, drum beats or whole `.mid`/`.kar` files with a time to play them, and the synth plays them in time – the music under karaoke, the jam band, the coach and Blocks' ♪ blocks. MIDI keyboards come back as `ovos.midi.input`. The music goes down while Emkay speaks and listens – and stays down between the two, so an answer to a question is heard over the band. |
| <img src="../images/icons/ovos-PHAL-plugin-peers.png" width="44"> | **[ovos-PHAL-plugin-peers](https://github.com/emkay-voice/ovos-PHAL-plugin-peers)** | **Sharing and lending** between devices on the LAN ([chapter 9](09-sharing-and-lending.md)). |
| <img src="../images/icons/ovos-PHAL-plugin-sync.png" width="44"> | **[ovos-PHAL-plugin-sync](https://github.com/emkay-voice/ovos-PHAL-plugin-sync)** | **My Emkay**: your devices as one assistant, synced through a sealed storage ([chapter 7](07-together.md)). |
| <img src="../images/icons/ovos-PHAL-plugin-home.png" width="44"> | **[ovos-PHAL-plugin-home](https://github.com/emkay-voice/ovos-PHAL-plugin-home)** | **The home** manager: every brand behind one contract, `ovos.home.*` ([chapter 10](10-the-home.md)). |
| <img src="../images/icons/ovos-PHAL-plugin-media-output.png" width="44"> | **[ovos-PHAL-plugin-media-output](https://github.com/emkay-voice/ovos-PHAL-plugin-media-output)** | **The house's speakers**, room by room, behind one contract, `ovos.media.output.*`: *"play it in the living room"* on a Chromecast, a Snapcast group or a Home Assistant player – the speaker fetches the music itself. Kinds of speakers are plugins. |
| <img src="../images/icons/ovos-PHAL-plugin-media-lender.png" width="44"> | **[ovos-PHAL-plugin-media-lender](https://github.com/emkay-voice/ovos-PHAL-plugin-media-lender)** | **A search of the house's music**, for other devices to play: it asks the house's media providers and gives each result an address of the house's ([chapter 9](09-sharing-and-lending.md#music)). |
| <img src="../images/icons/ovos-PHAL-plugin-calendar.png" width="44"> | **[ovos-PHAL-plugin-calendar](https://github.com/emkay-voice/ovos-PHAL-plugin-calendar)** | The household's **calendars, lists and schedules** behind one contract, `ovos.calendar.*` and `ovos.lists.*`, with sources as plugins. |
| <img src="../images/icons/ovos-PHAL-plugin-network-scanner.png" width="44"> | **[ovos-PHAL-plugin-network-scanner](https://github.com/emkay-voice/ovos-PHAL-plugin-network-scanner)** | **What is on the network, who is home and whether the internet works**: scans with mDNS and the neighbour table, follows the devices you choose by their MAC, and tells the bus when someone comes home or leaves and when the internet goes and comes back – router or provider. No root, nothing sent out; the page *On the network* in the control panel. Comes with Emkay Home ([chapter 8](08-emkay-home.md#who-is-home-and-the-internet)). |
| <img src="../images/icons/ovos-PHAL-plugin-netpolicy.png" width="44"> | **[ovos-PHAL-plugin-netpolicy](https://github.com/emkay-voice/ovos-PHAL-plugin-netpolicy)** | Which services may reach the internet, **enforced in the device's firewall**, and *local only* – for Emkay Home and any OVOS on Linux ([chapter 11](11-privacy.md)). |
| <img src="../images/icons/ovos-PHAL-plugin-esphome.png" width="44"> | **[ovos-PHAL-plugin-esphome](https://github.com/emkay-voice/ovos-PHAL-plugin-esphome)** | **Any OVOS as a device in Home Assistant**, found by itself under ESPHome – no integration to install: what it hears and says, its state, volume, microphone and sleep, *Say* and *Ask*, restart and the machine's sensors. And the other way: Home Assistant's states on the bus and its actions for skills, with no token. And, if you like, an **Assist satellite**: OpenVoiceOS hears the wake word, Home Assistant's pipeline hears, thinks and answers. Every Emkay device is one, with its own update, brain and face ([chapter 18](18-on-a-device.md#in-home-assistant)). |
| <img src="../images/icons/ovos-phal-plugin-ha-link.png" width="44"> | **[ovos-phal-plugin-ha-link](https://github.com/emkay-voice/ovos-phal-plugin-ha-link)** | Links the device to **Home Assistant**, so it shows up there with the OpenVoiceOS integration ([chapter 10](10-the-home.md#home-assistant)). |
| <img src="../images/icons/ovos-network-log.png" width="44"> | **[ovos-network-log](https://github.com/emkay-voice/ovos-network-log)** | The **network log** for any OVOS: every request, by host and who asked – never what was said. Optionally sent on the bus as `ovos.network.request`. |
| <img src="../images/icons/ovos-xray.png" width="44"> | **[ovos-xray](https://github.com/emkay-voice/ovos-xray)** | The **x-ray** for any OVOS: how each sentence was understood – what was heard, which part of the pipeline took it and how sure it was, what left the device, which voice answered. Emkay's x-ray screen and AI Teacher show it ([chapter 5](05-menus.md#x-ray-how-emkay-understood-it)). |

## Speech

How Emkay hears and speaks **on the device**, in the browser. The browser ones need nothing installed on the device; the models are downloaded once. The Wyoming ones are for an OVOS on a machine of its own, and use speech another machine in the house already runs.

| | Plugin | What it does |
|---|---|---|
| <img src="../images/icons/ovos-stt-plugin-whisper-browser.png" width="44"> | **[ovos-stt-plugin-whisper-browser](https://github.com/emkay-voice/ovos-stt-plugin-whisper-browser)** | **Whisper on the device**: the recording never leaves it. A model per language ([stt-models](https://github.com/emkay-voice/stt-models): Danish uses the national Røst model, small devices a light one). |
| <img src="../images/icons/ovos-stt-plugin-browser.png" width="44"> | **[ovos-stt-plugin-browser](https://github.com/emkay-voice/ovos-stt-plugin-browser)** | The **browser's own speech recognition** – on the device where the browser can (`processLocally`), else the browser maker's service (shown in amber). |
| <img src="../images/icons/design-speaks.png" width="44"> | **[phoonnx](https://github.com/TigreGotico/phoonnx)** (`ovos-tts-plugin-phoonnx`) | **OpenVoiceOS' own voice, on the device.** Emkay is Miro in every language, Emkayla is Dii; both are free for private use, schools and clubs that don't charge; anyone who charges asks first ([the voices' licences](03-emkay-in-a-browser.md#the-voices-licences)). After the voice is downloaded, nothing leaves the device to speak. |
| <img src="../images/icons/ovos-tts-plugin-browser.png" width="44"> | **[ovos-tts-plugin-browser](https://github.com/emkay-voice/ovos-tts-plugin-browser)** | The **browser's own voices** (`speechSynthesis`) – the answer for small devices that can't run phoonnx. |
| <img src="../images/icons/ovos-stt-plugin-wyoming.png" width="44"> | **[ovos-stt-plugin-wyoming](https://github.com/emkay-voice/ovos-stt-plugin-wyoming)** | **Speech recognition from any Wyoming server**, such as the Whisper app in Home Assistant – the device needs no model of its own. New: an alpha, not on PyPI yet. |
| <img src="../images/icons/ovos-tts-plugin-wyoming.png" width="44"> | **[ovos-tts-plugin-wyoming](https://github.com/emkay-voice/ovos-tts-plugin-wyoming)** | **A voice from any Wyoming server**, such as the Piper app in Home Assistant. New: an alpha, not on PyPI yet. |
| <img src="../images/icons/design-hears.png" width="44"> | **[hey-emkay-wakeword](https://github.com/emkay-voice/hey-emkay-wakeword)** | The training of **"Hey Emkay"** – an openWakeWord model, trained on synthetic speech. |

## Sound and media

| | Plugin | What it does |
|---|---|---|
| <img src="../images/icons/ovos-audio-plugin-browser.png" width="44"> | **[ovos-audio-plugin-browser](https://github.com/emkay-voice/ovos-audio-plugin-browser)** | The **player** for music, radio and podcasts: ovos-media plays them in the browser's `<audio>` element, over the bus – instead of mpv or VLC, which a browser can't start. Plays your own music from a folder (`file://`) too. |
| <img src="../images/icons/ovos-video-plugin-browser.png" width="44"> | **[ovos-video-plugin-browser](https://github.com/emkay-voice/ovos-video-plugin-browser)** | The **player** for video, its sibling: films play on the screen itself ([chapter 4](04-the-screen.md#music-video-and-maps)), and so does a station's own player that is a web page, as in the [television skill](13-skills.md#radio-and-television). |
| <img src="../images/icons/ovos-ocp-tts-plugin.png" width="44"> | **[ovos-ocp-tts-plugin](https://github.com/emkay-voice/ovos-ocp-tts-plugin)** | Plays **text read aloud as media**: a `tts//…` address becomes that sentence in the device's own voice – so a fairy tale can be paused and continued like a song. |
| <img src="../images/icons/ovos-media-provider-ha-music.png" width="44"> | **[ovos-media-provider-ha-music](https://github.com/emkay-voice/ovos-media-provider-ha-music)** | **Music Assistant through Home Assistant**: *"play Kim Larsen in the living room"*, on the room's speaker. |
| <img src="../images/icons/ovos-media-provider-peer.png" width="44"> | **[ovos-media-provider-peer](https://github.com/emkay-voice/ovos-media-provider-peer)** | **The house's music as the Emkay's own results**, borrowed with peers and played on the Emkay – or, with a room said (*"… i stuen"*), on the house's speaker there. |
| <img src="../images/icons/ovos-media-provider-my-radio.png" width="44"> | **[ovos-media-provider-my-radio](https://github.com/emkay-voice/ovos-media-provider-my-radio)** | **"Play the radio"** with no station named plays *your* radio: the station played last on the device, or always the one you choose in the control panel. In the image for [a device of its own](18-on-a-device.md); not in Emkay in a browser yet. |
| <img src="../images/icons/ovos-audio-transformer-plugin-autovolume.png" width="44"> | **[ovos-audio-transformer-plugin-autovolume](https://github.com/emkay-voice/ovos-audio-transformer-plugin-autovolume)** | **Auto volume**: listens to the room on the device and speaks up when it is noisy, softly when it is quiet – and learns from the times you set the volume yourself. |
| <img src="../images/icons/ovos-audio-transformer-plugin-noise-level.png" width="44"> | **[ovos-audio-transformer-plugin-noise-level](https://github.com/emkay-voice/ovos-audio-transformer-plugin-noise-level)** | **Noise level**: how loud it is in the room, in decibels, and whether it is louder than a limit – for Inside Voice, or any skill that asks (`ovos.noise.watch`). |
| <img src="../images/icons/ovos-audio-transformer-plugin-overheard-manners.png" width="44"> | **[ovos-audio-transformer-plugin-overheard-manners](https://github.com/emkay-voice/ovos-audio-transformer-plugin-overheard-manners)** | **Overheard manners**: someone in the room says *"av for helvede!"*, and Emkay gently remarks on it. Listens locally, sharing the listener's speech recognition; nothing is sent. |

## Thinking

Plugins that change who answers.

| | Plugin | What it does |
|---|---|---|
| <img src="../images/icons/ovos-assist-pipeline-plugin.png" width="44"> | **[ovos-assist-pipeline-plugin](https://github.com/emkay-voice/ovos-assist-pipeline-plugin)** | A **pipeline step**: what Home Assistant's Assist recognizes goes to Home Assistant; everything else stays with OVOS. Or, as its last step, **Home Assistant as the brain**: everything the device's own skills don't take goes to the assistant chosen in Home Assistant – an Emkay *display* with Home Assistant ([chapter 18](18-on-a-device.md#where-emkay-thinks)). |
| <img src="../images/icons/ovos-peer-persona-plugin.png" width="44"> | **[ovos-peer-persona-plugin](https://github.com/emkay-voice/ovos-peer-persona-plugin)** | **A persona another device lends, as your own**: the house's large model, asked only when nothing on the Emkay knew ([chapter 9](09-sharing-and-lending.md#the-houses-assistant)). |

## Home brands, speakers and calendar sources

Plugins for the managers above. Each is small, in its own repo, found by its entry point.

| | Plugin | What it does |
|---|---|---|
| <img src="../images/icons/ovos-home-plugin-dirigera.png" width="44"> | **[IKEA DIRIGERA](https://github.com/emkay-voice/ovos-home-plugin-dirigera)** | IKEA lights, outlets, blinds, air purifiers, sensors and remotes – on the LAN. |
| <img src="../images/icons/ovos-home-plugin-hue.png" width="44"> | **[Philips Hue](https://github.com/emkay-voice/ovos-home-plugin-hue)** | Hue lights, rooms, scenes, sensors and switches – the bridge's local API. |
| <img src="../images/icons/ovos-home-plugin-shelly.png" width="44"> | **[Shelly](https://github.com/emkay-voice/ovos-home-plugin-shelly)** | Relays, plugs, dimmers, covers and sensors – each Shelly on the LAN. |
| <img src="../images/icons/ovos-home-plugin-openhab.png" width="44"> | **[openHAB](https://github.com/emkay-voice/ovos-home-plugin-openhab)** | openHAB's semantic model – locations, equipment, points – over its REST API and event stream. |
| <img src="../images/icons/ovos-home-plugin-homey.png" width="44"> | **[Homey Pro](https://github.com/emkay-voice/ovos-home-plugin-homey)** | Homey's devices and zones, over its local Web API with an API key. |
| <img src="../images/icons/ovos-home-plugin-hubitat.png" width="44"> | **[Hubitat](https://github.com/emkay-voice/ovos-home-plugin-hubitat)** | The devices you give Maker API, with their rooms – Maker API and the hub's event socket. |
| <img src="../images/icons/ovos-home-plugin-zigbee2mqtt.png" width="44"> | **[Zigbee2MQTT](https://github.com/emkay-voice/ovos-home-plugin-zigbee2mqtt)** | Zigbee lights, sensors, remotes and group scenes – over your own MQTT broker. |
| <img src="../images/icons/ovos-home-plugin-ihc.png" width="44"> | **[LK IHC](https://github.com/emkay-voice/ovos-home-plugin-ihc)** | The lights, outlets and sensors of an IHC installation, with the project's rooms. |
| <img src="../images/icons/ovos-home-plugin-homeassistant.png" width="44"> | **[Home Assistant (home)](https://github.com/emkay-voice/ovos-home-plugin-homeassistant)** | What Home Assistant exposes to voice assistants, as one more brand. |
| <img src="../images/icons/ovos-home-plugin-demo.png" width="44"> | **[Demo house](https://github.com/emkay-voice/ovos-home-plugin-demo)** | A whole house that isn't there – for tests, the control panel and Emkay Dev. |
| <img src="../images/icons/ovos-media-output-plugin-cast.png" width="44"> | **[Chromecast and DLNA](https://github.com/emkay-voice/ovos-media-output-plugin-cast)** | Chromecasts, Google and Nest speakers, TVs, and DLNA renderers like Sonos – found on the network. |
| <img src="../images/icons/ovos-media-output-plugin-snapcast.png" width="44"> | **[Snapcast](https://github.com/emkay-voice/ovos-media-output-plugin-snapcast)** | A Snapcast server's groups: one room or many, in sync. |
| <img src="../images/icons/ovos-media-output-plugin-kodi.png" width="44"> | **[Kodi](https://github.com/emkay-voice/ovos-media-output-plugin-kodi)** | A Kodi on the television – LibreELEC, OSMC, CoreELEC or a PC – as a speaker and a screen, with the channels and films it has itself. |
| <img src="../images/icons/ovos-media-output-plugin-ha.png" width="44"> | **[Home Assistant (speakers)](https://github.com/emkay-voice/ovos-media-output-plugin-ha)** | Every media player in Home Assistant, in its area, through the link to Home Assistant. |
| <img src="../images/icons/ovos-calendar-plugin-ics.png" width="44"> | **[ICS calendars](https://github.com/emkay-voice/ovos-calendar-plugin-ics)** | Calendar addresses: the school, the sports club, the bin collection, holidays. |
| <img src="../images/icons/ovos-calendar-plugin-caldav.png" width="44"> | **[CalDAV calendars](https://github.com/emkay-voice/ovos-calendar-plugin-caldav)** | Calendars and task lists straight from a CalDAV server – Nextcloud, iCloud, Fastmail, Radicale, Baïkal, mailbox.org – for a house without Home Assistant. |
| <img src="../images/icons/ovos-calendar-plugin-homeassistant.png" width="44"> | **[Home Assistant (calendars)](https://github.com/emkay-voice/ovos-calendar-plugin-homeassistant)** | Every calendar and to-do list in Home Assistant – and so Google Calendar, Microsoft 365, Todoist, Bring!, its local calendar and shopping list. |
| <img src="../images/icons/ovos-calendar-plugin-sync.png" width="44"> | **[My calendars everywhere](https://github.com/emkay-voice/ovos-calendar-plugin-sync)** | Your own calendars, schedules and lists on every device of yours, through My Emkay. |

## Radio and television

Where the [TV and radio skills](13-skills.md#radio-and-television) get their channels, stations and programmes. One small
plugin for each source, so you choose which to have. The providers don't work around logins, borders or copy protection, and
a broadcaster that says no has no provider.

The television's channels are in <img src="../images/icons/ovos-media-provider-tv.png" width="22">
**[ovos-media-provider-tv](https://github.com/emkay-voice/ovos-media-provider-tv)**, a media provider: *"play UN TV"*, with or without the TV
skill. It keeps the providers below, their terms, the channels you add yourself and the control panel's page. The skill comes with it.

| | For the TV | What it has |
|---|---|---|
| <img src="../images/icons/ovos-tv-provider-archive.png" width="44"> | **[ovos-tv-provider-archive](https://github.com/emkay-voice/ovos-tv-provider-archive)** | Old films and cartoons from the Internet Archive, chosen by hand and free to show. Nothing to accept. |
| <img src="../images/icons/ovos-tv-provider-public.png" width="44"> | **[ovos-tv-provider-public](https://github.com/emkay-voice/ovos-tv-provider-public)** | The United Nations' and the European Union's own television, with their programmes. Nothing to accept. |
| <img src="../images/icons/ovos-tv-provider-youtube.png" width="44"> | **[ovos-tv-provider-youtube](https://github.com/emkay-voice/ovos-tv-provider-youtube)** | YouTube channels you follow and live news channels, in YouTube's own player. Nothing to accept. |
| <img src="../images/icons/ovos-tv-provider-peertube.png" width="44"> | **[ovos-tv-provider-peertube](https://github.com/emkay-voice/ovos-tv-provider-peertube)** | Channels and playlists you follow on any PeerTube server, in the server's own player. Nothing to accept. |
| <img src="../images/icons/ovos-tv-provider-twitch.png" width="44"> | **[ovos-tv-provider-twitch](https://github.com/emkay-voice/ovos-tv-provider-twitch)** | Twitch channels you follow, live, in Twitch's own player. You turn it on yourself. |
| <img src="../images/icons/ovos-tv-provider-dr.png" width="44"> | **[ovos-tv-provider-dr](https://github.com/emkay-voice/ovos-tv-provider-dr)** | DR1, DR2 and DR Ramasjang, live, in Denmark. You turn it on yourself. |
| <img src="../images/icons/ovos-tv-provider-dk-regions.png" width="44"> | **[ovos-tv-provider-dk-regions](https://github.com/emkay-voice/ovos-tv-provider-dk-regions)** | Five of Denmark's regional TV stations, live, in Denmark. You turn it on yourself. |

The radio's stations are in <img src="../images/icons/ovos-media-provider-radio.png" width="22">
**[ovos-media-provider-radio](https://github.com/emkay-voice/ovos-media-provider-radio)**, a media provider: *"play P1"*, with or without the radio
skill. It keeps the providers below, their terms, the stations you add yourself and the control panel's page. The skill comes with it.

| | For the radio (you turn each of them on yourself) | What it has |
|---|---|---|
| <img src="../images/icons/ovos-radio-provider-dr.png" width="44"> | **[ovos-radio-provider-dr](https://github.com/emkay-voice/ovos-radio-provider-dr)** | Danmarks Radio, P1 to P8 |
| <img src="../images/icons/ovos-radio-provider-freeview.png" width="44"> | **[ovos-radio-provider-freeview](https://github.com/emkay-voice/ovos-radio-provider-freeview)** | The programmes of British and Irish stations; you add the stations yourself |
| <img src="../images/icons/ovos-radio-provider-rnz.png" width="44"> | **[ovos-radio-provider-rnz](https://github.com/emkay-voice/ovos-radio-provider-rnz)** | RNZ National and RNZ Concert, New Zealand |
| <img src="../images/icons/ovos-radio-provider-kexp.png" width="44"> | **[ovos-radio-provider-kexp](https://github.com/emkay-voice/ovos-radio-provider-kexp)** | KEXP, Seattle |
| <img src="../images/icons/ovos-radio-provider-ebc.png" width="44"> | **[ovos-radio-provider-ebc](https://github.com/emkay-voice/ovos-radio-provider-ebc)** | Rádio MEC and Rádio Nacional, Brazil |
| <img src="../images/icons/ovos-radio-provider-camara.png" width="44"> | **[ovos-radio-provider-camara](https://github.com/emkay-voice/ovos-radio-provider-camara)** | Rádio Câmara, the radio of Brazil's Chamber of Deputies |
| <img src="../images/icons/ovos-radio-provider-fro.png" width="44"> | **[ovos-radio-provider-fro](https://github.com/emkay-voice/ovos-radio-provider-fro)** | Radio FRO, the free radio of Linz, Austria |
| <img src="../images/icons/ovos-radio-provider-freie-radios.png" width="44"> | **[ovos-radio-provider-freie-radios](https://github.com/emkay-voice/ovos-radio-provider-freie-radios)** | Free radios in Austria: Radio AGORA, CR 94.4, Radio Helsinki (Graz) and FREIRAD |
| <img src="../images/icons/ovos-radio-provider-err.png" width="44"> | **[ovos-radio-provider-err](https://github.com/emkay-voice/ovos-radio-provider-err)** | ERR, Estonia: Vikerraadio, Raadio 2, Klassikaraadio, Raadio 4 and Raadio Tallinn |
| <img src="../images/icons/ovos-radio-provider-abc.png" width="44"> | **[ovos-radio-provider-abc](https://github.com/emkay-voice/ovos-radio-provider-abc)** | ABC, Australia: Radio National, triple j, Classic, NewsRadio and the local stations |
| <img src="../images/icons/ovos-radio-provider-rtbf.png" width="44"> | **[ovos-radio-provider-rtbf](https://github.com/emkay-voice/ovos-radio-provider-rtbf)** | RTBF, Belgium: La Première, VivaCité, Musiq3, Classic 21 and Tipik |
| <img src="../images/icons/ovos-radio-provider-rts.png" width="44"> | **[ovos-radio-provider-rts](https://github.com/emkay-voice/ovos-radio-provider-rts)** | RTS, French-speaking Switzerland: RTS Première, Espace 2, Option Musique and Couleur 3 |
| <img src="../images/icons/ovos-radio-provider-vatican.png" width="44"> | **[ovos-radio-provider-vatican](https://github.com/emkay-voice/ovos-radio-provider-vatican)** | Vatican Radio in fourteen languages |
| <img src="../images/icons/ovos-radio-provider-romania.png" width="44"> | **[ovos-radio-provider-romania](https://github.com/emkay-voice/ovos-radio-provider-romania)** | Radio România: Actualități, Cultural, Muzical, Antena Satelor and more |

[ovos-broadcast-guide](https://github.com/emkay-voice/ovos-broadcast-guide) is the library both skills read a guide with (XMLTV). To make a provider:
[for the TV](https://github.com/emkay-voice/ovos-media-provider-tv/blob/main/docs/providers.md), [for the radio](https://github.com/emkay-voice/ovos-media-provider-radio/blob/main/docs/providers.md).

## Building instructions

Where [Build Buddy](13-skills.md#home-and-everyday) finds what to build. Each source is a small plugin that finds a product and
fetches its maker's own instructions when they are used. Nothing is bundled. Both are alphas and come with Emkay Home.

| | Plugin | What it does |
|---|---|---|
| <img src="../images/icons/ovos-build-buddy-plugin-lego.png" width="44"> | **[LEGO®](https://github.com/emkay-voice/ovos-build-buddy-plugin-lego)** | A set by its number or name, and LEGO's own booklets for it, in order. |
| <img src="../images/icons/ovos-build-buddy-plugin-ikea.png" width="44"> | **[IKEA](https://github.com/emkay-voice/ovos-build-buddy-plugin-ikea)** | A product by its name or article number, IKEA's own instructions, and the safety warnings in your language. |

[bricks-data](https://github.com/emkay-voice/bricks-data) is the set and part data behind it and
[Bricks](13-skills.md#home-and-everyday): Rebrickable's catalogue, rebuilt every week as small files, so a device fetches only the one it was asked about.

## For developers

| | Plugin | What it does |
|---|---|---|
| <img src="../images/icons/ovos-phal-plugin-quiet-hours-example.png" width="44"> | **[Quiet hours (example)](https://github.com/emkay-voice/ovos-phal-plugin-quiet-hours-example)** | A working PHAL plugin and a template: turns the voice down at 22:00 and back up at 07:00. |
| <img src="../images/icons/ovos-teacher-core.png" width="44"> | **[ovos-teacher-core](https://github.com/emkay-voice/ovos-teacher-core)** | The shared library behind Emkay's teachers: lessons, levels, curriculum maps, learners, the board and the progress report – a new teacher is engines plus content ([chapter 12](12-learning.md#how-it-is-built)). |
| <img src="../images/icons/ovos-patient-listening.png" width="44"> | **[ovos-patient-listening](https://github.com/emkay-voice/ovos-patient-listening)** | Hear a late answer without the wake word, the OVOS way (the listener's hybrid mode), with a kind "take your time" – for teachers, board games and quizzes. |
| <img src="../images/icons/ovos-gui-web.png" width="44"> | **[ovos-gui-web](https://github.com/emkay-voice/ovos-gui-web)** | Not a plugin either: **the screen** – the face and what skills show, as a GUI-1 client for the web. Emkay's screen, and usable on any OVOS from a browser or as a library; faces come as packs ([chapter 4](04-the-screen.md)). |
| <img src="../images/icons/ovos-gui-tui.png" width="44"> | **[ovos-gui-tui](https://github.com/emkay-voice/ovos-gui-tui)** | **The screen in a terminal**: the face in half blocks – Emkay's, visage's or the Mark 1's – with speech bubbles, and skills' pages as text. Works with any OVOS, and is kept small as a reference for GUI-1. On [a device of its own](18-on-a-device.md#a-terminal) it is `emkay-face`. |
| <img src="../images/icons/terminal.png" width="44"> | **[Emkay Terminal](https://github.com/emkay-voice/terminal)** | Not a plugin, but a part you add the same way: a **shell into the running Emkay** – files, logs, OVOS' own tools, `pip`, `git`, `xray` – installed like a skill (`emkay-terminal` on PyPI) when you turn it on. Not on by default, not on phones, behind the settings lock ([chapter 16](16-terminal.md)). |
| <img src="../images/icons/design-emkay.png" width="44"> | **[ovos-routing-judge](https://github.com/emkay-voice/ovos-routing-judge)** | *Who took an utterance, and was it the skill that should have?* One judge for the tools that replay test sentences against OVOS (Klondike, the store's nightly test). Going to OpenVoiceOS. |
| <img src="../images/icons/ovos-bus-names.png" width="44"> | **[ovos-bus-names](https://github.com/emkay-voice/ovos-bus-names)** | Not a plugin but a small library: **one message, two names**. OpenVoiceOS' specifications give the old bus messages new `ovos.*` names, and not every release channel has got there yet. With it a skill or plugin hears both names, runs once and sends the old name, so it works on stable, testing and alpha alike. Python and JavaScript; Emkay's skills and plugins use it (alpha). |
| <img src="../images/icons/ovos-prospector.png" width="44"> | **[ovos-prospector](https://github.com/emkay-voice/ovos-prospector)** | **OpenVoiceOS' whole ecosystem as answers**, from [OVOS Atlas](https://emkay.ai/atlas/) and [Klondike](https://emkay.ai/klondike/): which skills exist for something, everything about a repo, who sends and hears a message, what a change would reach, which skill would take a sentence. An MCP server for your AI assistant, and a library for skills and your own Python – the [Prospector](13-skills.md#emkay-itself) skill is built on it (alpha). |

## Also in Emkay – plugins by others

Under Emkay's own plugins runs stock OpenVoiceOS. The parts that shape how
Emkay understands, hears and plays – made by OpenVoiceOS and others:

**Understanding**

| Plugin | From | What it does |
|---|---|---|
| [ovos-padatious](https://pypi.org/project/ovos-padatious/) | OpenVoiceOS | intents learned from example sentences – pre-trained for Emkay in GitHub Actions |
| [ovos-adapt-parser](https://pypi.org/project/ovos-adapt-parser/) | OpenVoiceOS | intents from keywords |
| [ovos-m2v-pipeline](https://pypi.org/project/ovos-m2v-pipeline/) | OpenVoiceOS | a small model that sorts sentences to skills, one model per language |
| [ovos-common-query-pipeline-plugin](https://pypi.org/project/ovos-common-query-pipeline-plugin/) | OpenVoiceOS | asks the question skills, keeps the best answer |
| [ovos-ocp-pipeline-plugin](https://pypi.org/project/ovos-ocp-pipeline-plugin/) | OpenVoiceOS | *"play …"* – OVOS Common Play |
| [ovos-common-reading-pipeline-plugin](https://pypi.org/project/ovos-common-reading-pipeline-plugin/) | andlo | *"read …"*, *"tell me a story"* – the reading providers' pipeline |
| [ovos-good-manners-pipeline-plugin](https://pypi.org/project/ovos-good-manners-pipeline-plugin/) | OpenVoiceOS | good manners about what is said to the assistant |
| [ovos-utterance-normalizer](https://pypi.org/project/ovos-utterance-normalizer/) | OpenVoiceOS | tidies up what was heard before the pipeline |
| [ovos-utterance-corrections-plugin](https://pypi.org/project/ovos-utterance-corrections-plugin/) | OpenVoiceOS | fixes words speech recognition often gets wrong |
| [ovos-utterance-plugin-cancel](https://pypi.org/project/ovos-utterance-plugin-cancel/) | OpenVoiceOS | *"… never mind"* cancels the sentence |
| [ovos-typed-slots-transformer](https://pypi.org/project/ovos-typed-slots-transformer/) | OpenVoiceOS | numbers, dates and the like in intents |
| [keyword-template-matcher](https://pypi.org/project/keyword-template-matcher/), [ahocorasick-ner](https://pypi.org/project/ahocorasick-ner/) | OpenVoiceOS | finding the known words and names in a sentence, for the transformers |
| [ovos-number-parser](https://pypi.org/project/ovos-number-parser/), [ovos-date-parser](https://pypi.org/project/ovos-date-parser/) | OpenVoiceOS | *"twenty-five"*, *"next Tuesday"* – numbers and dates in every language, for skills and transformers |

**Hearing, speaking and the screen**

| Plugin | From | What it does |
|---|---|---|
| [ovos-ww-plugin-openwakeword](https://pypi.org/project/ovos-ww-plugin-openwakeword/) | OpenVoiceOS | the wake word plugin OVOS' config names for *"Hey Emkay"* – run in the page with openWakeWord's models |
| [ovos-ww-plugin-precise-onnx](https://pypi.org/project/ovos-ww-plugin-precise-onnx/) | OpenVoiceOS | *"Hey Mycroft"* – run in the page with precise-onnx-js |
| [ovos-stt-plugin-server](https://pypi.org/project/ovos-stt-plugin-server/) | OpenVoiceOS | OpenVoiceOS' public speech servers – only if chosen |
| [ovos-tts-plugin-server](https://pypi.org/project/ovos-tts-plugin-server/) | OpenVoiceOS | OpenVoiceOS' public voice servers – only if chosen |
| [ovos-gui](https://pypi.org/project/ovos-gui/) | OpenVoiceOS | the screen service: keeps each skill's pages – drawn by [ovos-gui-web](04-the-screen.md) |
| [ovos-audio](https://pypi.org/project/ovos-audio/) | OpenVoiceOS | speech output and its dialog and TTS transformers |
| [ovos-media](https://pypi.org/project/ovos-media/) | OpenVoiceOS | music, radio and podcasts, as on a device – with the page's `<audio>` as its player |

**Media and the rest**

| Plugin | From | What it does |
|---|---|---|
| [ovos-media-provider-local](https://pypi.org/project/ovos-media-provider-local/) | OpenVoiceOS | your own music from a folder on the device |
| [ovos-media-provider-news](https://pypi.org/project/ovos-media-provider-news/) | OpenVoiceOS | the news |
| [ovos-media-provider-pyradios](https://pypi.org/project/ovos-media-provider-pyradios/) | OpenVoiceOS | internet radio |
| [ovos-wikipedia-plugin](https://pypi.org/project/ovos-wikipedia-plugin/) | OpenVoiceOS | Wikipedia, for the Wikipedia skill |
| [ovos-control-panel](https://pypi.org/project/ovos-control-panel/) | OpenVoiceOS | the control panel ([chapter 6](06-control-panel.md)) |
| [ovos-persona](https://pypi.org/project/ovos-persona/) | OpenVoiceOS | personas – installed only when *Ask the house's assistant* is turned on |

The exact lists are Emkay's [`requirements/`](https://github.com/emkay-voice/emkay/tree/main/requirements).

## The messages, in one place

The contracts the plugins answer, so other devices can take part. Each links to where it is described.

| Namespace | What | Answered by |
|---|---|---|
| `mycroft.volume.*`, `ovos.phal.sensor`, `ovos.phal.camera.*` | volume, sensors, camera – as OVOS' own plugins | the browser plugin; OVOS' device plugins |
| `ovos.kiosk.*` | full screen, keep awake, install as app | the browser plugin |
| `ovos.local_only*` | local only ([chapter 11](11-privacy.md#local-only)) | the browser plugin, netpolicy |
| `ovos.network.request` | one request went out (sent, not asked) | Emkay, ovos-network-log, peers |
| `ovos.xray.*` | how a sentence was understood, step by step; a screen opening it | ovos-xray, Emkay's x-ray screen, AI Teacher, Guardian |
| `ovos.midi.*` | notes, files, keyboards | ovos-phal-plugin-midi |
| `ovos.jamband.background.*` | background music for other skills (the coach) | ovos-skill-jamband |
| `ovos.karaoke.sing` | sing a song | ovos-skill-karaoke |
| `ovos.home.*` | the home ([chapter 10](10-the-home.md#the-contract)) | ovos-PHAL-plugin-home |
| `ovos.calendar.*`, `ovos.lists.*` | calendars, lists, schedules | ovos-PHAL-plugin-calendar |
| `ovos.presence.arrived`, `ovos.presence.left` | someone came home or left (sent, not asked) | ovos-PHAL-plugin-network-scanner |
| `ovos.internet.lost`, `ovos.internet.back` | the internet went or came back – router or provider (sent, not asked) | ovos-PHAL-plugin-network-scanner |
| `ovos.netscan.*` | scan, who is home, the internet ([SPEC](https://github.com/emkay-voice/ovos-PHAL-plugin-network-scanner/blob/main/SPEC.md)) | ovos-PHAL-plugin-network-scanner |
| `ovos.media.search`, `ovos.media.featured` | a search of the house's music ([chapter 9](09-sharing-and-lending.md#music)) | ovos-PHAL-plugin-media-lender |
| `ovos.media.output.*` | the house's speakers, room by room | ovos-PHAL-plugin-media-output |
| `ovos.build_buddy.*` | start or offer a build; find, open and draw instructions – lent by the house | ovos-skill-build-buddy |
| `ovos.sync.*` | events and values across your devices ([chapter 7](07-together.md#for-skills-the-bus)) | ovos-PHAL-plugin-sync |
| `ovos.peers.*` | sharing and lending ([chapter 9](09-sharing-and-lending.md#on-the-bus)) | ovos-PHAL-plugin-peers |
| `ovos.attention*` | get the user's attention (notification, come to the front) | the browser plugin |
| `ovos.face.*`, `visage.face.*` | the face: expressions, which face, asleep ([chapter 4](04-the-screen.md#the-face)) | the screen, ovos-gui-web; visage |
