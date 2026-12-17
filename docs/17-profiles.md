# 17. Ready-made profiles

## The idea

Emkay starts on its defaults, and you change what you want afterwards. That is
right for your own Emkay. But sometimes you want to hand someone an Emkay that
is **already set up for something**:

- a **tester** or a **reviewer** who should see exactly the skills, the
  language and the change you want them to look at;
- a **class** where every tablet should be the same, with the teachers at the
  right level;
- a **reception**, a **library** or a stand at a fair, where Emkay should start
  fresh for every new person, with the settings locked;
- **someone you show Emkay to** – the fun things, chosen for their age.

A **profile** does that. It is a small file that describes one Emkay, and one
link starts it. The ready-made ones are on
[emkay.ai/profiles](https://emkay.ai/profiles/) as cards, with a *Start* button
and a QR code.

> A profile never touches the Emkay you already have. Each one runs in its own
> storage, named after the profile. Your own Emkay is still at app.emkay.ai.

## Starting one

| The link | What it starts |
|---|---|
| `app.emkay.ai/?setup=demo-family` | one of emkay.ai's own profiles (they live in `web/setups/` in [emkay-voice/emkay](https://github.com/emkay-voice/emkay/tree/main/web/setups)) |
| `app.emkay.ai/?setup=demo-family&lang=da-DK` | the same, in Danish – each language is its own Emkay |
| `app.emkay.ai/?setup=https://example.org/my.json` | a profile file anywhere on the net (the site must allow it to be read: CORS) |
| `app.emkay.ai/#setup=eyJpZCI6…` | the whole profile inside the link – the part after `#` never reaches a server |
| `app.emkay.ai/pr/312/?setup=review-everything` | a test build of a pull request (listed at app.emkay.ai/boot/) with a profile: the change, the skills and the language in one link |

**Share my setup** in Emkay (*⚙ → Backup & share*) copies a link of the Emkay you
have now – its language, its Light or full Emkay, and the skills it added or left
out. Never a code, a key or anything said. It is a `#setup=` link, so you can
paste it in a message or make a QR code of it.

## What a profile can say

```json
{
  "id": "school-mads-12",
  "name": "School – Mads, 12",
  "lang": "da-DK",
  "base": "light",
  "age": 12,
  "learner": "Mads",
  "skills": {
    "only":   ["ovos-skill-geography", "ovos-skill-wikidata"],
    "add":    ["ovos-teacher-core", "ovos-skill-math-teacher"],
    "remove": ["ovos-skill-karaoke"]
  },
  "settings": { "listener": { "save_utterances": false } },
  "lock": false,
  "persist": "once",
  "terminal": true,
  "scripts": { "routing.sh": "xray \"what time is it\"\n" },
  "emkay": "b/435"
}
```

| Key | What it does |
|---|---|
| `id` | its name – letters, digits and `-`. Its storage is named after it. |
| `name` | what Emkay says when it starts ("Set up as …") |
| `lang` | the language. Left out: the device's own, or `&lang=` in the link. |
| `base` | `light` ([Emkay Light](03-emkay-in-a-browser.md)) or `full` |
| `age`, `learner` | who it is for. The teachers ([chapter 12](12-learning.md)) get a learner of that name, at the grade for that age, so they start at the right level and don't ask who is there. An age **never** turns on a teacher a parent has to turn on. |
| `skills.only` | only these skills – plus Emkay's own (the face, "I don't understand", volume, Guardian, the store, the screen, the time) |
| `skills.add` | installed at the first start, as the store's *Get* does – a name, a name with a version, or straight from GitHub (below) |
| `skills.remove` | left out |
| `settings` | a piece of `mycroft.conf` ([chapter 2](02-openvoiceos.md)). The control panel's code and Emkay's own bookkeeping can't be set. |
| `lock` | the settings locked, with a code nobody knows ([chapter 6](06-control-panel.md)) |
| `persist` | `once` – laid in at the first start, then a normal Emkay you can change. `never` – a kiosk, below. |
| `terminal`, `scripts` | the terminal opens beside Emkay, with the scripts in `~/scripts` – below |
| `emkay` | which Emkay it runs in – below |

## Pinned: exactly this version

To show what you are working on, or to make a bug come back exactly as it
was, a profile can pin things down.

**A skill's version, or a skill from GitHub.** In `skills.add` and
`skills.only`:

| Written as | Installs |
|---|---|
| `ovos-skill-yatzy` | the newest |
| `ovos-skill-yatzy==0.4.2` | that version (`>=`, `<`, `~=` work too) |
| `github:you/ovos-skill-coffee` | straight from the repository, its default branch |
| `github:you/ovos-skill-coffee@fix-dice` | a branch, a tag or a commit |

A skill from GitHub is installed the same way as a `?install=github:` link
([chapter 15](15-making-skills.md)). It hasn't been through the store's
checks, so a profile from elsewhere says so **in red** on its card, with the
repositories named, before it starts.

**Emkay itself.** `"emkay"` names the Emkay the profile runs in: `"stable"`,
a build (`"b/435"`), a pull request's test build (`"pr/340"`) or a version
(`"0.1.0"`: its newest build). These are the versions
[app.emkay.ai/boot/](https://app.emkay.ai/boot/) lists. Before anything
starts, Emkay moves to that version with the profile; one that is already
it stays. A build that isn't kept any more says so, and the profile runs in
the Emkay that opened it.

## Try it in Emkay – a link in the skill's repository

A skill's own repository can say how it is meant to be tried, in
`.emkay/profile.json` beside the code:

```json
{
  "id": "try-ovos-skill-coffee",
  "name": "Try ovos-skill-coffee",
  "lang": "da-DK",
  "skills": { "add": ["github:you/ovos-skill-coffee@main"] }
}
```

Then the README can have a link that starts it –
`https://app.emkay.ai/?setup=https://raw.githubusercontent.com/you/ovos-skill-coffee/main/.emkay/profile.json`
– and anyone who reads about the skill can see it working, in the language
and at the age it is made for, without installing anything. The skill
template has both ([chapter 15](15-making-skills.md)).

It is the same file **Emkay Code** starts its Emkay with: *Emkay: Start with
a profile…* lists the project's own (`.emkay/profile.json`, or several in
`.emkay/profiles/`) and emkay.ai's, and the status bar shows which one runs.
Each profile gets its own storage in the dev Emkay too, so a test in Danish at
age 8 never mixes with one in English as a grown-up.

## Asked first

A link that can set up an Emkay can also be used to trick someone – to send
what is said to someone else's server, or to keep it. So a profile from
**anywhere else than emkay.ai** always shows a card first, with what it will do
in plain words, and **Start it** or **No, start my own Emkay**. Settings that send
speech elsewhere or keep what is said are shown in red. A profile you said yes
to is not asked about again, unless it changes.

emkay.ai's own profiles don't ask: they are part of Emkay and tested with it.

## Kiosks: fresh for every person

`"persist": "never"` is for a public place. Every start begins from the profile:
the settings, the skills' data and what was said are gone; the skills it
installed and the speech models stay, so a start doesn't fetch them again. The
settings are always locked. After a while with nobody using it (`idle_reset`,
3 minutes unless the profile says otherwise) Emkay starts over by itself – never
while it listens or speaks – so the next person finds a fresh Emkay.

Kiosk mode only comes from emkay.ai's own profiles. A link from elsewhere can't
turn someone's Emkay into a locked kiosk.

A kiosk listens when the microphone is **tapped** – it doesn't listen for a
wake word in a public room (a profile can say `"tap_to_talk": false`).

A microphone in a public room should be honest about itself. Print the sign at
`app.emkay.ai/sign.html?lang=da-DK` (any of Emkay's languages) and put it next
to the screen: what it is, how to talk to it, and that what is said is
understood on the device and not kept ([chapter 11](11-privacy.md)). How to
keep a device on Emkay and nothing else is on
[emkay.ai/kiosk](https://emkay.ai/kiosk/).

## For testers: scripts and the terminal

A profile with `terminal` opens [Emkay Terminal](16-terminal.md) beside Emkay,
and its `scripts` are put in `~/scripts`. The welcome names them – **they never
run by themselves** – and says so when they came from somewhere else than
emkay.ai, so you can look at them with `cat` first.

```sh
sh ~/scripts/routing.sh             # run one – again and again; edit it with nano
emkay replay -n 3 > repro.sh        # the last three questions, as a script
emkay debug --xray | issue "Dice"   # what happened with them, straight into an issue
```

`emkay debug --xray` adds who took each of the last sentences, how, and how
long it took; what was said is left out unless `--all`. `--trace trace.json`
saves every bus message as a file to attach. With `repro.sh` in the issue,
whoever picks it up gets exactly the same run.

## My whole Emkay – moving it, or keeping a backup

A profile is the light kind you can share: no codes, no keys. *⚙ → Backup &
share → Save my whole Emkay* is everything – the control panel's code, the
connections, every skill's settings, the teachers' learners, My Emkay's group
– so it is **never a link, only a file**, `emkay-<date>.emkay`, locked with a
passphrase you choose. Without the passphrase nobody can open it; write it down
somewhere safe.

*Backup & share → Restore from a file* opens it again: the passphrase, then what
it holds, then **Replace this Emkay** (moving it here) or **Run it beside**
(in its own storage, like a profile, with its own link). The models and other
downloads are not in the file; they are fetched again.

## A new Emkay from My Emkay, already set up

On my.emkay.ai, *Add an Emkay* asks **Set it up like**: Emkay's defaults, one
of your Emkays as it is now ("like the kitchen"), or one of emkay.ai's
profiles. The QR code still holds only the join code and a name; the new
Emkay joins, reads the setup from the group, lays it in and starts again –
joined, synced and set up. Every Emkay in a group shares its own setup (never a
code) so the others can be made like it ([chapter 7](07-together.md)).

## Making your own

1. Write the JSON file – start from one of
   [emkay.ai's own](https://github.com/emkay-voice/emkay/tree/main/web/setups).
2. Put it where a browser can read it (a gist's *raw* link, your own site, a
   repo on GitHub Pages) – or skip that and make a `#setup=` link of it.
3. Open `app.emkay.ai/?setup=<its address>`, and check the card says what you meant.
4. Share the link, or a QR code of it.

A profile that would be good for others – a new demo, a class, a kind of kiosk
– can be suggested as a pull request to `web/setups/` in emkay-voice/emkay.
