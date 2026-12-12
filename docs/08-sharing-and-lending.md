# 8. Sharing and lending

<img src="../images/icons/ovos-PHAL-plugin-peers.png" width="64" align="right">

## The idea

The Emkay on the bedroom tablet runs in a browser. It hears, understands and
answers by itself – but a browser can't reach the IKEA hub on the network.
The Raspberry Pi by the router can. With **peers**, the Pi *lends* the home,
the tablet *borrows* it, and *"turn off the light in the living room"* works
on the tablet.

That makes Emkay a middle way between standing alone and being a satellite:

> **The house lends what belongs to the household, My Emkay carries what
> belongs to you, and the thinking stays on each Emkay.**

An Emkay borrows a **tool** the browser doesn't have – hardware, the network,
a key, a lot of computing power – never the thinking itself.

<img src="../images/diagrams/lending.svg" alt="The house lends the home, its music, the family calendar and a big model; an Emkay borrows them over WebRTC on the LAN, sending only the command and getting the answer" width="760">

## What can be lent, and what can't

| Lent | Never lent |
|---|---|
| the home (lights, heat, blinds, sensors) | what was heard, or audio |
| a search in the house's music | the session, the intent pipeline |
| the family calendar and lists | configuration and settings |
| a question to the house's model | installing anything |
| | a person's own accounts – those are My Emkay's |

## The rules

- **Nothing changes for skills.** The home skill sends `ovos.home.set` and gets
  `ovos.home.set.response`, as always. It doesn't know the home is on the Pi.
  The room the request was said in comes along.
- **Only what is lent crosses** – namespaces of bus messages (like `ovos.home`),
  grouped as **read** (*may ask*), **control** (*may control*) and **admin**.
- **The lender decides** what it lends and to whom. On the house page, a
  switch per Emkay: *may control the home*, or *may only ask*.
- **On the LAN only.** Devices connect with WebRTC, encrypted, with **no STUN
  server and no relay** – nobody outside the house learns that they meet.
- **Guardian sees what crosses.** Every request to another device is in the
  network log (`"kind": "peer"`), so *"what just happened?"* can say which
  device was asked – never the data itself.
- **When the lender is away,** peers answers for it, and the skill can say in a
  sentence which device isn't answering. Everything borrowed fails gracefully.

## Two kinds of group

- **My devices** – one person's devices, the group from My Emkay
  ([chapter 6](06-together.md)). Nothing extra to set up.
- **The house** – everybody's devices in one home, sharing *only* what is
  lent. It has its own secret: the Pi lending the lights never holds anyone's
  My Emkay secret, and family members never see each other's.

A device can be in one of each, and looks in My devices first.

### The house is its own meeting place

Devices find each other through sealed files in a storage. For the house that
storage is **the house itself** – Emkay Home serves it at
`https://<house>/peers-store/`. No GitHub, no account; the address and
certificate are the ones the Emkays already trust from being added.

## What the house lends

### The home

The house lends `ovos.home` – every brand it knows, in one home
([chapter 9](09-the-home.md)). An Emkay with its own home plugin uses its own instead.

### Music

The house searches **its own media** (local files, a NAS, Jellyfin, radio)
and the Emkay plays it. Both sides are OVOS' new media providers: the house
runs a small lender that asks its providers, and the Emkay has a provider that
asks the house. Streams come from the house's own https address, one track per
token, so no share or Jellyfin key reaches the Emkay.

*"Play Kim Larsen in the living room"* plays it on **the house's speaker**
there instead: the house also lends its speakers (`ovos.media.output`) –
Chromecasts and DLNA speakers it finds, Snapcast groups, Home Assistant's
players – each in a room, set on the control panel's page *Speakers*. The
speaker fetches the music from the house itself, and *"pause"* and *"stop"*
said to the Emkay go there too.

### The calendar and lists

The family calendar, the shopping list and the household's schedules are the
house's, lent with peers. Your own calendar is yours and follows you with My
Emkay. *"What are we doing today?"* answers once, from both. More in
[chapter 12](12-skills.md#home-and-everyday).

### The house's assistant

The house can run a large model (Ollama, on a GPU). Each Emkay can turn on
**Ask the house's assistant when I don't know** under *Where should Emkay
think?* – off by default, and the switch says that the text of what you asked
is sent to the house.

It is done the OVOS way, so any OVOS with peers can use it:
[ovos-peer-persona-plugin](https://github.com/emkay-voice/ovos-peer-persona-plugin)
makes each persona the house lends a persona on the Emkay. The Emkay's own
pipeline still decides; the house's persona only answers what nothing on the
Emkay knew. Turning on *Local only* turns the switch off.

## On the bus

```
ovos.peers.get              {} -> devices, what this device lends and borrows
ovos.peers.changed          (sent) a device came, went, or lends something else
ovos.peers.offer.update     {"ns", "offer": bool, "groups"?}   what this device lends
ovos.peers.borrow.update    {"ns", "borrow": bool, "from"?}    what it borrows, and from whom
ovos.peers.permit           {"device", "ns", "groups"}         what a device in the house may do here
ovos.peers.house.pair       {} -> {"code"}                     the code to join the house (show it as a QR)
ovos.peers.house.join       {"code"}
ovos.peers.house.leave      {}
ovos.peers.test             {} -> {"ok"}: ask every lender something harmless
```

An **offer** names a namespace, its requests by group, its events, and
optionally which message answers a request (`answers`), how long it may take
(`timeout`) and whether a device must turn it on first (`opt_in` – the
assistant is). The full design: [SPEC.md](https://github.com/emkay-voice/ovos-PHAL-plugin-peers/blob/main/SPEC.md)
and [docs/LENDING.md](https://github.com/emkay-voice/ovos-PHAL-plugin-peers/blob/main/docs/LENDING.md).

## In the menus

- **Emkay ⚙ → Connections → The house** – join, and what the house lends:
  *Home · Music · Speakers · Calendar · Assistant*.
- **Where should Emkay think?** – the assistant switch.
- **The house page → Emkays in the house** – per Emkay, what it may do.
- **Control panel → The house** – the same on any OVOS, with *Try it*.

Repos: [ovos-PHAL-plugin-peers](https://github.com/emkay-voice/ovos-PHAL-plugin-peers) ·
[ovos-peer-persona-plugin](https://github.com/emkay-voice/ovos-peer-persona-plugin)
