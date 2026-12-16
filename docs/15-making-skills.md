# 15. Making skills

<img src="../images/icons/dev.png" width="64" align="right">

## The idea

Making a skill for a voice assistant used to mean setting up a Linux machine,
a Python environment and a lot of patience. **Emkay Dev** makes it something a
kid, a school class or a curious parent can start on in a minute – and then
leads them on, step by step, into the real developer tools and the whole
OpenVoiceOS world.

> No installation, no account, no cloud, no subscription – it all runs in
> your own browser, with a real OpenVoiceOS next to what you are making.

There are two ways in, to the same kind of skill:

| | **Emkay Blocks** | **Emkay Code** |
|---|---|---|
| | <img src="../images/pictures/blocks.jpg" alt="Emkay Blocks" width="220"> | <img src="../images/pictures/code.jpg" alt="Emkay Code" width="220"> |
| For | anyone who would never open VS Code | anyone ready for real code |
| What | skills from blocks, like Scratch | VS Code in the browser with Emkay next to the code |
| Where | [blocks.emkay.ai](https://blocks.emkay.ai) | [code.emkay.ai](https://code.emkay.ai) |
| Makes | intent, answer, fallback, media and reading skills | every kind of skill and plugin |
| Repo | [blocks](https://github.com/emkay-voice/blocks) | [code](https://github.com/emkay-voice/code) |

Both start at [dev.emkay.ai](https://dev.emkay.ai) ([dev](https://github.com/emkay-voice/dev)).

## Emkay Blocks

<img src="../images/icons/blocks.png" width="48" align="right">

Put blocks together – *when someone says … say …* – and hear Emkay answer a
second later. The blocks make plain Python, a real OVOS skill.

- **Ways to start**: a sentence, a question (*the answer is …*), *when nobody
  understood*, *something to play*, *something to read*, every day at, every
  few minutes, on a date, when a message comes on the bus, when Home Assistant says.
- **The screen, the face and sound**: pictures, another face for Emkay, notes
  and drums on Emkay's synth, *sing* (karaoke), *the jam band plays*.
- **The home**: *turn the kitchen off*, *when a door opens* – your own small
  automations, for any brand ([chapter 10](10-the-home.md)). Opened from Emkay
  Home, the blocks know the house's real names.
- **An adventure**: rooms, the ways between them, things, what happens when you
  look at, take or use something, and hints for *help* – with your own pictures
  and music from the jam band. The skill hands it to the
  [adventure engine](13-skills.md#games-and-adventures), so you play it like
  *Emkay in Space* or *Emkay's Quest*: *"let's play"* and its title.
- **Your own blocks**, made of blocks (or of a little Python when it gets advanced).
- **"Show me how"**: Emkay explains while it builds, like a teacher.

When it gets complicated, Blocks nudges you on: *this is easier in Emkay Code.*

## Emkay Code

<img src="../images/icons/code.png" width="48" align="right">

The real [VS Code](https://vscode.dev) in the browser, with the **Emkay Code**
extension (`emkay-voice.emkay-code`, on the VS Code Marketplace and Open VSX).
Write a skill, save, and talk to it in the Emkay next to your code. *Emkay:
New skill* starts from a template – the example skills, among them every
Blocks example – and the view of what was heard, who answered and what was
said is right there.

Bigger games are plain OVOS skills too – open [Pixman](https://github.com/emkay-voice/ovos-skill-pixman)
or [Star Patrol](https://github.com/emkay-voice/ovos-skill-star-patrol) in Emkay Code to see how a
game takes what is said first (converse), draws its screen and plays the jam band underneath.
[Light Trails](https://github.com/emkay-voice/ovos-skill-light-trails) and
[The Worm](https://github.com/emkay-voice/ovos-skill-worm) show a game that keeps on going: a
clock of its own, and the listener kept listening without the wake word while you play.

When your skill doesn't answer, open a terminal (*Emkay: Open Terminal*) and
ask `xray why "your sentence" <your skill>` – it tells you who took the
sentence instead. `xray test <your skill>` runs its golden utterances
([chapter 16](16-terminal.md)).

Emkay Dev deliberately uses the standard VS Code: it introduces newcomers to
the real developer universe rather than a toy of our own.

## Where a finished skill goes

| To | How |
|---|---|
| **This Emkay** | it runs next to the blocks or the code already |
| **Another of your Emkays** | *Install on…* through [My Emkay](07-together.md#my-emkay) – choose the bedroom one |
| **The house** | 🏠 *To the house*, from Blocks served by Emkay Home |
| **GitHub** | your own repo – the way to share it with others |
| **dev.emkay.ai/gallery** | *See my skill*: show it to others, if you choose to (a button – never by itself) |

### The store

Nobody publishes to the [Emkay store](https://store.emkay.ai). A skill gets
there by being well made:

1. it is released on GitHub and published on PyPI,
2. [Klondike](https://andlo.github.io/ovos-klondike-mercantile/) finds it (its
   GitHub topics!) and calls it *Looks Complete*,
3. the store's nightly test loads it – in Emkay, and on a real OpenVoiceOS like Emkay Home.

The store then shows whether it is for **Emkay**, **Emkay Home** or both.
Providers and plugins without example sentences are tested by loading without
errors and without network calls a browser refuses.

<img src="../images/pictures/store.jpg" alt="The Emkay store" width="260">

## The house rules

emkay-voice's skills and plugins look and feel alike – in the store, on GitHub
and on PyPI – because they follow a short handbook,
**[emkay-voice/design](https://github.com/emkay-voice/design)**. The essentials:

| | |
|---|---|
| **Names** | OpenVoiceOS' own: `ovos-skill-…`, `ovos-PHAL-plugin-…` – one per repo |
| **Icons** | a 512 px tile with rounded corners, one clear symbol; four families: *Emkay* (the face, for Emkay itself), *Tile* (for any OVOS), *Teacher* (navy), *Example* (blue, dashed); brands use their own logo |
| **README** | the icon and name first, what it does, what to say, settings, languages, Category and Tags, License last with *Made by emkay-voice* |
| **Languages** | all twelve of Emkay's, for everything a user hears or reads |
| **Control panel** | `controlpanel.json` for a page, else `settingsmeta.json` ([chapter 6](06-control-panel.md#pages-from-skills-and-plugins)) |
| **License** | Apache-2.0, everywhere |
| **Versions** | `0.1.0a1`, `0.1.0a2` … while alpha; a tag `vX.Y.Z` publishes to PyPI |
| **Topics** | `emkay`, `openvoiceos`, `ovos`, `ovos-skill` or `ovos-plugin` – right away, or Klondike can't find it |
| **Code that isn't used** | is removed, not left behind |

`python tools/audit.py` in the design repo checks every repo against the
handbook; it runs every day and keeps one issue up to date.

The **reference skill** – the one to look at when in doubt – is
[ovos-skill-exercise-coach](https://github.com/emkay-voice/ovos-skill-exercise-coach).

## Giving back

What turns out well goes to OpenVoiceOS as pull requests: templates, fixes,
pages for the control panel, whole repos (relicensed Apache-2.0 first). Emkay
is built on OpenVoiceOS, and it should leave OpenVoiceOS better than it found it.

## Testing in a particular Emkay: profiles

A skill made for eight-year-olds in Danish should be tested in such an Emkay.
In Emkay Code, *Emkay: Start with a profile…* starts the dev Emkay with one of
emkay.ai's profiles, or the project's own `.emkay/profile.json` – in git, so
everyone who opens the project tests against the same Emkay. The status bar
shows which profile runs; each has its own storage. No profile in the project
yet? The list offers to make one.

The same file gives the README a **Try it in Emkay** link, with the skill
straight from GitHub – the template has it. What a profile can say, versions
and GitHub skills included, is in [chapter 17](17-profiles.md).
