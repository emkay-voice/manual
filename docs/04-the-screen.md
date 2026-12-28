# 4. The screen

<img src="../images/icons/ovos-gui-web.png" width="64" align="right">

## The idea

Emkay's screen is its face. When Emkay has something to show – the weather, a
timer, a song, a lesson – the face makes room for it, and comes back when it
is done. On a phone the face shrinks to a small badge in the corner. On a wide
screen it moves to the side. Either way you can always see that Emkay is
there, and whether it is listening, thinking or speaking.

> The screen is a face that makes room – not a menu with a face on it.

What Emkay says can be written in a **speech bubble** from the face. When it
asks something, the question and its answers come in the bubble too, so you
can tap instead of talking. And when nothing happens, the face doesn't freeze:
it looks around, yawns, gets tired – and at night it falls asleep.

<img src="../images/pictures/screen-phone.jpg" alt="Four phone screens: Emkay's face at rest; the weather in Kvistgård with the face as a small badge in the corner; a fairy tale written in a speech bubble from the badge; the question Shall I start a timer for the eggs? with Yes and No buttons in the bubble" width="760">

The screen is [ovos-gui-web](https://github.com/emkay-voice/ovos-gui-web). It
was written for Emkay, and it works on any OpenVoiceOS: it shows the same
pages a skill shows on a device with a screen, and it takes about 20 KB to
download.

## What you see

### Waiting

At rest the face is big and alone. After a while it starts to live a little:
it glances up, down and to the sides now and then, and blinks twice. The longer
nothing happens, the more it yawns, and its eyes get tired.

When the room is dark the face falls fast asleep: eyes shut, and a slow *Zzz*
where the mouth was. Saying *"Hey Emkay"* or a tap wakes it. Emkay knows it is
dark from the device's light sensor, where the browser can read one, or from
its **bedtime**: between 22:00 and 06:00, when nothing has happened for ten
minutes, Emkay sleeps. The hours can be changed, or bedtime switched off, in
*⚙ → Screen*. OpenVoiceOS' own *"go to sleep"* looks the same.

<img src="../images/pictures/screen-life.jpg" alt="Four faces: at rest; yawning with heavy lids and a round open mouth; tired, with the lids half down; and asleep, eyes shut and a small Zzz where the mouth was" width="760">

A **screensaver** such as [Hygge](13-skills.md#home-and-everyday) – candles,
snow and fish – fills the whole screen with no face over it. A touch shows the
face for a moment, so you can talk.

### Listening, thinking and speaking

| The face | Means |
|---|---|
| seven small bars where the mouth is | **listening** – say what you want |
| the eyes look up | **thinking** |
| a highlight spins round the eyes | still thinking – it takes a while |
| the mouth moves with the words | **speaking** – the mouth shapes come from the voice itself |
| sad for a moment | nobody could answer the question |

Skills can make faces too: happy, proud, laughing at a joke, surprised. Which
faces there are, and how a skill asks for one, is under
[For those who make skills](#the-face).

### When a skill shows something

On a phone the skill's page fills the screen, and the face sits as a badge in
the bottom corner. On a wide screen – a tablet on its side, a PC, a TV – the
whole face moves to the left and the page comes in beside it. The change
glides, both ways.

<img src="../images/pictures/screen-wide.jpg" alt="A wide screen: Emkay's face on the left, the weather for Kvistgård on the right" width="760">

- **A tap** where nothing is to be pressed listens, just like a tap on the face.
- **A swipe** sideways goes back.
- **Several pages** – a skill can show more than one – get dots at the bottom.
  Tap a dot, or swipe, to turn the page.
- **A page that changes all the time**, like the jam band's chords, changes in
  place, without flickering.

### Speech bubbles

What Emkay says can be written in a speech bubble pointing at the face. The
words come in as they are said – never ahead, so a joke's punchline shows when
you hear it. A short line, like an answer or a punchline, is written big. The
bubble goes a few seconds after the last line, or at once when you ask
something new.

Speech bubbles are on from the start. You turn them off in *⚙ → Screen*.

### Questions

When Emkay asks *yes or no*, or *which one*, the question comes in the bubble,
and the answers come as buttons in the same bubble. Tap one, or just say it.

When a skill has a page on the screen and asks a question – a teacher asking
*"how many slices are coloured?"* about the picture it shows – the question
comes in a bubble over the page. Then you can see that Emkay is waiting for an
answer. The page itself stays the skill's own.

### Music, video and maps

<img src="../images/pictures/screen-media.jpg" alt="Four phone screens: a music player with the cover, a seek bar, play controls, shuffle, repeat, volume and the queue; a video of Big Buck Bunny with the same controls; a map of Kvistgård with a pin and zoom buttons; a teacher's page about fractions with the question How many slices are coloured? in a bubble" width="760">

- **Music** gets a whole player: the cover (and, behind everything, the cover
  blurred), a seek bar to drag, previous, play and pause, next, shuffle and
  repeat, the volume, and the queue to pick the next song from.
- **Video** plays on the screen itself, with the same look and the same
  buttons as the music – and a button for full screen. A tap on the picture
  pauses it.
- **A map** is a real map, from [OpenStreetMap](https://www.openstreetmap.org),
  with a pin and buttons to zoom. With [*local only*](11-privacy.md) on, no map
  pictures are fetched: the place's name and coordinates are shown instead.

*Big Buck Bunny © Blender Foundation, CC BY 3.0. Map © OpenStreetMap contributors.*

### Faces

Emkay's own face is the one from its app icon. You can choose another in
*⚙ → Screen*: visage's face, the Mycroft **Mark 1** with its LED eyes and matrix
mouth, or one of visage's other faces – robot, retro, scanner, pod, camera,
LED, orbit, buddy and hybrid. Every face can listen, think, speak, look around,
yawn and sleep.

<img src="../images/pictures/screen-faces.jpg" alt="Six other faces: visage's lens eyes, the robot's square eyes, the retro LED rings, the Mark 1 faceplate, buddy's dot eyes and smile, and orbit's single camera eye" width="760">

A skill can change the face too – [Emkay Blocks](15-making-skills.md) has blocks
for it – and Emkay keeps the face it was given for the next start.

## The settings

Everything about the screen is in *⚙ → Screen* ([chapter 5](05-menus.md#emkays-settings)):

| Setting | What it does | From the start |
|---|---|---|
| **Full screen** · **Keep the screen on** · **Install as an app** | for a screen that is Emkay's alone | off |
| **Face** | which face Emkay has | Emkay |
| **Speech bubbles: show what Emkay says** | what Emkay says, written in a bubble from the face | on |
| **Screensavers fill the screen** | Hygge and the photo frame with no face over them; off: the face stays as a badge over them | on |
| **Sleep at night** (from – to) | asleep when nothing has happened for 10 minutes | on, 22:00–06:00 |

Nothing here is behind the [settings lock](05-menus.md#the-settings-lock):
it is only how the screen looks.

## For those who make skills

Everything in this part is OpenVoiceOS' own way to use a screen. A skill made
like this works on Emkay, on a Mark II and on any other OVOS device with a
screen.

### Show something

The quickest way is one of OVOS' ready-made pages, the GUI-1 *templates*:

```python
self.gui.show_text("Pancakes need eggs, milk and flour.", title="Pancakes")
self.gui.show_image("https://example.org/pancake.jpg", caption="Pancakes")
```

There is a template for text, a picture, a list, a grid, a table, a clock, a
timer, the weather, a map, a media player and a question. A skill that shows
its own page (OVOS' own skills have pages for the clock, the weather, timers
and the music) is drawn from the same data the page gets. A page ovos-gui-web
doesn't know shows what it can read – a picture, or a title and a text – and
otherwise the face stays.

### A page of your own, as data

A skill can bring its own page for ovos-gui-web: a small JSON file,
`gui/web/<Page>.json`, next to the `gui/qt5/<Page>.qml` other screens use. The
page is a tree of building blocks – headings, text, a big number, pictures,
lists, buttons – and `{{key}}` puts in the values the skill sets with
`self.gui["key"] = …`. Here is the jam band's band, a grid of instruments to tap:

```json
{
  "format": "ovos-page/1",
  "children": [
    { "type": "big", "text": "{{chord}}" },
    { "type": "list", "style": "grid", "each": "{{band}}",
      "item": { "title": "{{.icon}}", "label": "{{.name}}", "on": "{{.on}}",
                "event": "toggle", "data": { "part": "{{.part}}" } } }
  ]
}
```

A tap on an instrument sends the event `toggle` with its part back to the
skill, just as a button on a QML page does. The page is data, not code: it
can't do anything but show and send events, so a page from any skill is safe
to show next to your settings. All the blocks are in
[PAGES.md](https://github.com/emkay-voice/ovos-gui-web/blob/main/docs/PAGES.md).

### Questions

Ask as always – `self.ask_yesno(…)`, `self.ask_selection(…)` or
`self.get_response(…)`. On the screen the question comes in the speech bubble,
and Emkay listens for the answer by itself when the question has been said.
To offer buttons as well, show the `SYSTEM_confirm` or `SYSTEM_select`
template; a tap comes back to the skill as a GUI event, e.g. `confirm` with
`{"answer": true}`.

### The face

A skill sends a message on the bus to make a face:

```
ovos.face.expression  {"name": "proud", "seconds": 3}
ovos.face.expression  {"steps": [{"name": "look-up", "seconds": 0.5}, {"name": "happy"}]}
ovos.face.set         {"preset": "robot", "colours": "mint"}         -> ovos.face.state
ovos.face.get                                                       -> ovos.face.state
ovos.face.dark        {"dark": true}
```

- `ovos.face.expression` takes any name on the
  [sheet of expressions](https://github.com/emkay-voice/design/tree/main/faces) –
  happy, proud, laughing, wink, singing, loving, surprised, dizzy and the
  rest – or a few in a row (`steps`). A face that can't draw one uses the
  nearest it can. While Emkay speaks, the eyes keep the expression and the
  mouth follows the words.
- `ovos.face.set` changes the face or its parts: eyes, mouth, colours – or a
  whole new face, sent as data. `ovos.face.state` says what the face is now,
  and every name there is for each part.
- `ovos.face.dark` puts a resting face to sleep, and `{"dark": false}` wakes it.

visage's names, `visage.face.*`, work too, so what was made for visage works
here.

### Full screen

A screensaver says `"fullscreen": true` in its data. Then its page fills the
whole screen, with no face over it.

### Video

Video goes through [ovos-media](https://github.com/OpenVoiceOS/ovos-media), as
on any device. In Emkay the screen is the video player – the plugin
`ovos-media-video-plugin-screen` in
[ovos-video-plugin-browser](14-plugins.md#sound-and-media) – so a skill that
finds a video only has to play it. It also shows a station's own player, which
is a web page.

## How it works

<img src="../images/diagrams/screen.svg" alt="In the worker, a skill shows a page and ovos-gui keeps every skill's pages and values; ovos-core and ovos-audio speak, listen and think on the bus. In the page, the bridge turns ovos-gui's messages into GUI-1 frames, and ovos-gui-web draws the face, the page, speech bubbles and buttons. Taps and answers go back on the bus." width="760">

- **ovos-gui** runs in the [worker](03-emkay-in-a-browser.md#how-it-fits-together)
  with the rest of OpenVoiceOS. It keeps the pages each skill has shown and the
  values they show – the same ovos-gui as on any device.
- **The bridge** in the page reads ovos-gui's messages – the ones the Mark II's
  screen reads – and turns them into **GUI-1** frames. GUI-1 is OpenVoiceOS'
  newer, simpler protocol for screens: a page is a template and its data.
  On a device the bridge can be left out: ovos-gui-web talks to a GUI-1 adapter
  instead (`ovos-gui-plugin-visage`).
- **ovos-gui-web** draws. The face is drawn on a 2D canvas; the pages are plain
  HTML; the speech bubbles follow what ovos-audio says it is playing, word by
  word.
- What happens on the bus – listening, thinking, speaking, stop – reaches the
  face the same way. A tap, an answer or a page turned goes back on the bus.

### Faces are packs

A face is a **pack**: a description of which eyes and which mouth to draw,
where they sit, the shape of the small badge and the colours (the format is
`ovos-face/1`, in
[FACE_PACKS.md](https://github.com/emkay-voice/ovos-gui-web/blob/main/docs/FACE_PACKS.md)).

- A **data pack** is a JSON file. It runs no code, so it may come from anywhere
  – a link, a skill, a face made in Emkay Blocks.
- A **code pack** brings new kinds of eyes and mouths. It runs in the page, so
  it only loads from Emkay itself. The Mark 1 and visage's other faces are code
  packs, loaded only when one is chosen.

### Light, on purpose

Until December 2026 Emkay showed the face of
[ovos-gui-visage](https://github.com/OscillateLabsLLC/ovos-gui-visage), the
reference screen for OpenVoiceOS, in a frame. Visage is made with Flutter,
which on the web is heavy for a phone that also runs a whole OpenVoiceOS. So
ovos-gui-web began as a test of one question: is a screen written for the web
lighter? Measured the same way (a slow device, the face at rest, the median of
three runs):

| | downloaded | first picture | busy each second at rest |
|---|---|---|---|
| ovos-gui-web | 20 KB | 0.4 s | 138 ms |
| visage on the web | 2,553 KB | 5.5 s | 994 ms |

Visage does more than this test shows, and it is still the reference:
ovos-gui-web follows its behaviour and the GUI-1 spec, and what is found here
goes back to visage and the spec. Its faces, mouth shapes and timing are
ported from visage – see [Thanks](21-thanks.md).

### Tested

- **Unit tests** for the protocol, the pages, the face and the player, on every push.
- **End to end**: the built screen in a headless Chrome against a real
  OpenVoiceOS GUI stack, in CI.
- **In Emkay**: probes that start Emkay in a browser and check the screen –
  a page, an answer, a tap, a timer, video, the face over the bus, sleeping.
- **By hand**: the [test-screen profile](17-profiles.md#for-testers-scripts-and-the-terminal) puts Emkay Terminal
  and a set of scripts on a device; each script says what it tests and what
  you should see.

### Elsewhere

ovos-gui-web is not tied to Emkay. On a Raspberry Pi or a PC running
OpenVoiceOS it can be opened in a browser and pointed at the bus
(`?legacy=ws://<device>:8181/core`), or at a GUI-1 adapter. It is also a small
library for a page of your own: `mount()` puts the screen in an element, and
the face can be used on its own. How is in its
[README](https://github.com/emkay-voice/ovos-gui-web#run-it).

Repos: [ovos-gui-web](https://github.com/emkay-voice/ovos-gui-web) ·
[emkay](https://github.com/emkay-voice/emkay) (`web/gui-web.js`) ·
[design/faces](https://github.com/emkay-voice/design/tree/main/faces)
