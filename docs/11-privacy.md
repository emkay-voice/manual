# 11. Privacy you can check

<img src="../images/pictures/privacy.jpg" alt="Asked &quot;who hears what I say?&quot;, Emkay answers in a speech bubble from the face in the corner: &quot;Only I do. What you say is recognised right here on the device, by ovos-stt-plugin-whisper-browser, and doesn't leave it.&quot;" width="260" align="right">

## The idea

Every voice assistant says it respects your privacy. Emkay tries to make it
something you can **look at and switch**, not just a promise:

- **By default nothing you say leaves the device.** The wake word, speech
  recognition and the voice run on the device.
- **The screen shows where your voice goes** – the listening icon, all the time.
- **Emkay keeps a log** of everything it contacts on the network – and
  never what you said.
- **You can ask it**: *"What did you send out today?"*, *"Who hears what I say?"*
- **You can close the door**: *"Go offline"* – local only.

<br clear="all">

## The network log

<img src="../images/icons/ovos-network-log.png" width="48" align="right">

Everything Emkay, its skills and its plugins fetch is logged: **when, which
host, how much, who asked** (the skill or plugin), and the service in plain
words. **Never the path, the query or the body** – some services carry what
you said in the address, and the log must not become the thing it is there
to show.

```json
{"t": 1794863530091, "host": "stt.openvoiceos.pt", "method": "POST", "status": 200,
 "bytes": 52, "who": "ovos-stt-plugin-server", "kind": "stt",
 "service": "speech recognition (OpenVoiceOS server)"}
```

- In Emkay: the listening icon → **What was sent out?**, day by day and service by service.
- Kept for 7 days, on the device (`~/.local/state/emkay/network.jsonl`).
- Each entry is also sent on the bus as `ovos.network.request`, so skills
  (Guardian) and other tools can follow it.
- Emkay Home keeps the same log for the house, shown on the house page – and
  marks a host the house hadn't talked to the week before.
- A request to another Emkay (peers) is logged as `"kind": "peer"`.

On a normal OVOS device, [ovos-network-log](https://github.com/emkay-voice/ovos-network-log)
gives the same log.

## Guardian

<img src="../images/icons/ovos-skill-guardian.png" width="48" align="right">

[Guardian](https://github.com/emkay-voice/ovos-skill-guardian) is the voice of
privacy. It reads the log and asks the device to switch:

| Say | Guardian answers |
|---|---|
| *"What did you send out today?"* | *"Wikipedia 3 times, the voice 2 times and the weather once."* |
| *"Who hears what I say?"* | where speech recognition happens: on the device, the browser's service, a server |
| *"What just happened?"* | what was heard, which skill took it, what it answered, and what went out meanwhile |
| *"Go offline"* / *"Go online"* / *"Are you online?"* | switches local only |

When Emkay is offline and a question needs the internet, Guardian can offer:
*"Shall I go online for a moment and try again?"* – it goes online for that
one question, asks it again, and goes offline again. The offer can be turned
off in the control panel.

## Local only

Say *"go offline"*, and **nothing you say leaves the device**. A green shield
on the listening icon shows it. It lasts across restarts.

| | Online (default) | Local only |
|---|---|---|
| Hears with | what you chose (by default on the device) | on the device, no server fallback |
| Speaks with | what you chose (by default on the device) | on the device, no server fallback |
| The network | open | closed – except Emkay's own site and downloading its speech models |

Skills that need the internet (weather, Wikipedia, radio, television) say they can't
reach it; local skills (time, timers, calculator, the offline wiki) keep
working. Refused requests are in the log, marked as blocked, so you can see
what tried. Switching back restores what you had.

Going offline and online **never needs the access code** – privacy is always
one tap or one sentence away.

### How it works – the OVOS way

Guardian only sends messages; the device's plugin does the switching:

```
ovos.local_only          {"enabled": bool}
ovos.local_only.status   {}
-> <type>.response       {"enabled": bool, "stt": module, "tts": module}
ovos.local_only.changed  {"enabled": bool, "stt": module, "tts": module}
```

| Device | Who answers |
|---|---|
| Emkay in a browser | [ovos-phal-plugin-browser](https://github.com/emkay-voice/ovos-phal-plugin-browser) – it switches STT/TTS, and the page refuses the network |
| Emkay Home and any OVOS on Linux | <img src="../images/icons/ovos-PHAL-plugin-netpolicy.png" width="24"> [ovos-PHAL-plugin-netpolicy](https://github.com/emkay-voice/ovos-PHAL-plugin-netpolicy) – the device's own firewall (nftables), so a skill can't go around it; also per service: `direct` or `blocked` |

Netpolicy refuses local only while speech is a server plugin – the device
would neither hear nor speak – unless you say that is really what you want.

## Things that listen to the room

Three audio plugins listen to the room, **on the device only** – nothing is
recorded or sent, and the listening menu says so. All three come with Emkay and
are **on from the start**. Each has its own page in the control panel (⚙ →
Control panel), where you can change it or turn it off. (On another OpenVoiceOS
you turn them on yourself.)

- <img src="../images/icons/ovos-audio-transformer-plugin-autovolume.png" width="24"> **Auto volume** – speaks up when the room is noisy, softly when it is quiet.
- <img src="../images/icons/ovos-audio-transformer-plugin-noise-level.png" width="24"> **Noise level** – how loud it is, one number a second, for Inside Voice.
- <img src="../images/icons/ovos-audio-transformer-plugin-overheard-manners.png" width="24"> **Overheard manners** – reacts, kindly, to swearing it overhears. It needs speech recognition on the device, as Emkay has from the start; with a server chosen instead, it stays off.

## Camera and sensors

The browser's sensors and camera are **off until you turn one on**, so
nothing asks for permission by surprise. The camera's "someone is there"
looks at a tiny grey copy of the picture, and only then for faces, with a
small model on the device. No picture is kept or leaves the device.

Repos: [ovos-skill-guardian](https://github.com/emkay-voice/ovos-skill-guardian) ·
[ovos-network-log](https://github.com/emkay-voice/ovos-network-log) ·
[ovos-PHAL-plugin-netpolicy](https://github.com/emkay-voice/ovos-PHAL-plugin-netpolicy) ·
Emkay's [local-only.md](https://github.com/emkay-voice/emkay/blob/main/docs/local-only.md)
and [network-log.md](https://github.com/emkay-voice/emkay/blob/main/docs/network-log.md)
