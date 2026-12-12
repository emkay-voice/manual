# 15. Emkay Terminal

<img src="../images/icons/terminal.png" width="64" align="right">

## The idea

Emkay is wrapped up and easy: you open a page and talk. But OpenVoiceOS has
always been for people who love to tinker too, and some of them love a
**shell** – a black window where you type a command, press Enter and see what
happens. **Emkay Terminal** is that window, into the very Emkay that is running.

It is the last step on Emkay Dev's ladder ([chapter 14](14-making-skills.md)):
first blocks, then a little Python, then all the code – and then the terminal,
where you can look at everything, change it and see it change.

> Like the rest of Emkay Dev: no installation, no account, no cloud, no
> subscription – it is all in your own browser.

It is **not on by default** and **not offered on phones** (unless it is already
turned on), and it sits **behind the settings lock** ([chapter 5](05-control-panel.md)).
A terminal can change Emkay's settings, install packages and edit skills – that
is the whole point of it – so it should be a choice, made by the person who
looks after the Emkay.

<img src="../images/pictures/terminal-welcome.svg" alt="Emkay Terminal's welcome: the little face, its title, and a first hint" width="640">

The repo is [emkay-voice/terminal](https://github.com/emkay-voice/terminal), on
PyPI as `emkay-terminal`.

## Getting in

- **In Emkay** – *About Emkay → Terminal*. The first time it asks to **turn it
  on**, which installs it like a skill. On a wide screen it opens on the left,
  with Emkay in a phone-wide column on the right, so you see and hear Emkay
  while you type; on a narrow one it opens over the face, and Emkay keeps
  listening behind it. *Over Emkay* / *Side by side* in its bar switches.
  `exit` or Ctrl+D closes it.
- **In Emkay Code** – as a terminal in VS Code, next to your code
  ([chapter 14](14-making-skills.md#emkay-code)).
- **On Emkay Home** – `emkay-home shell` over ssh opens the same terminal inside
  the house's assistant ([chapter 7](07-emkay-home.md)). Logging in over ssh
  greets you with the little face and says where to go. There is no terminal
  on the house's web pages: a shell on the network would be a risk for little gain.
- **On any OpenVoiceOS** – `pip install emkay-terminal`, then `emkay-terminal`.

The welcome is the installer's: the little face, the version, and a hint.
Never been in a terminal before? `help` lists every command, and **`man <command>`
explains one in plain words** – what it is for, how to write it, its options
and examples – like a real Linux manual page, written for a first-timer.

<img src="../images/pictures/terminal-man.svg" alt="man ls: NAME, SYNOPSIS, DESCRIPTION in plain words, OPTIONS, EXAMPLES" width="640">

## Finding your way

The folders are a real OpenVoiceOS' – `~/.config/mycroft`, `~/.local/share`,
`~/.local/state/mycroft` for the logs – plus one of Emkay's own:
**`/opt/emkay/skills`**, with a folder for every installed skill, so you don't
need to know where Python keeps them.

What you would expect from a shell is there: ↑ brings back what you typed,
**Tab** finishes commands, paths and arguments (`kill <Tab>` knows the skills,
`git clone github.com/emkay-voice/<Tab>` knows the repos), `|` sends one
command's output to the next, `>` and `>>` write it to a file, `&&` and `;` run
one after another, `$NAME` and `alias` work, and Ctrl+C stops what is running.

```
ologs -l error | grep weather | clip
ls -1 /opt/emkay/skills | wc -l
mkdir notes && cd notes
```

## The commands

There are about a hundred, in groups – the same groups as `help`. The list
below is made from the terminal's own words (see *Keeping it true* at the end).

<!-- commands: python tools/terminal.py -->

#### Files

| Command | What it does | For example |
|---|---|---|
| [`basename`](terminal/basename.md) | the last part of a path | `basename /opt/emkay/skills/hello/__init__.py .py` |
| [`cat`](terminal/cat.md) | show a file | `cat notes.txt` |
| [`cd`](terminal/cd.md) | go to a folder | `cd /opt/emkay/skills` |
| [`chmod`](terminal/chmod.md) | make a file runnable (+x), or not | `chmod +x hello.sh && ./hello.sh` |
| [`cp`](terminal/cp.md) | copy | `cp notes.txt notes-copy.txt` |
| [`dirname`](terminal/dirname.md) | the folder part of a path | `dirname /opt/emkay/skills/hello/__init__.py` |
| [`download`](terminal/download.md) | download a file to this device | `download notes.txt` |
| [`file`](terminal/file.md) | what kind of file | `file *` |
| [`find`](terminal/find.md) | find files by name | `find . -name '*.dialog'` |
| [`less`](terminal/less.md) (`more`) | read a file a page at a time | `less /opt/emkay/skills/<skill>/__init__.py` |
| [`ls`](terminal/ls.md) | list a folder | `ls` |
| [`mkdir`](terminal/mkdir.md) | make a folder | `mkdir projects` |
| [`mount`](terminal/mount.md) | what is mounted; -p mounts a folder from this device | `mount` |
| [`mv`](terminal/mv.md) | move or rename | `mv old-name.txt new-name.txt` |
| [`myfolder`](terminal/myfolder.md) | mount a folder from this device (as mount -p) | `myfolder` |
| [`nano`](terminal/nano.md) (`edit`) | edit a file | `nano notes.txt` |
| [`pwd`](terminal/pwd.md) | the folder you are in | `pwd` |
| [`rm`](terminal/rm.md) | remove | `rm notes-copy.txt` |
| [`stat`](terminal/stat.md) | about a file | `stat notes.txt` |
| [`touch`](terminal/touch.md) | make an empty file | `touch notes.txt` |
| [`tree`](terminal/tree.md) | a folder as a tree | `tree` |
| [`umount`](terminal/umount.md) (`unmount`) | take a mounted folder away again | `umount /mnt/my-skills` |
| [`upload`](terminal/upload.md) | upload files from this device | `upload` |

#### Text

| Command | What it does | For example |
|---|---|---|
| [`clip`](terminal/clip.md) (`clipboard`, `pbcopy`, `xclip`) | copy to the clipboard | `ologs -l error &#124; clip` |
| [`column`](terminal/column.md) | line up in columns (-t) | `column -t -s , people.csv` |
| [`cut`](terminal/cut.md) | pick columns | `cut -d , -f 1 people.csv` |
| [`diff`](terminal/diff.md) | compare two files | `diff old.txt new.txt` |
| [`echo`](terminal/echo.md) | write some text | `echo Hello` |
| [`expr`](terminal/expr.md) | count: expr 6 \* 7 | `expr 6 \* 7` |
| [`grep`](terminal/grep.md) | lines with a word or pattern | `grep hello *.dialog` |
| [`head`](terminal/head.md) | the first lines | `head notes.txt` |
| [`jq`](terminal/jq.md) | pick things out of JSON | `jq .lang settings.json` |
| [`nl`](terminal/nl.md) | number the lines | `nl notes.txt` |
| [`paste`](terminal/paste.md) (`pbpaste`) | what is on the clipboard | `paste` |
| [`printf`](terminal/printf.md) | write with a format: %s %d \n | `printf '%s has %d skills\n' Emkay 43` |
| [`rev`](terminal/rev.md) | lines backwards | `echo emkay &#124; rev` |
| [`sed`](terminal/sed.md) | replace text (s/old/new/g) | `sed 's/Hello/Hi/' hello.dialog` |
| [`seq`](terminal/seq.md) | count: seq 5, seq 2 10, seq 0 5 100 | `seq 5` |
| [`sort`](terminal/sort.md) | sort lines | `sort names.txt` |
| [`tail`](terminal/tail.md) | the last lines (-f keeps following) | `tail -n 20 notes.txt` |
| [`tee`](terminal/tee.md) | write to a file and pass it on | `ologs &#124; tee log.txt` |
| [`tr`](terminal/tr.md) | swap or delete characters | `echo hello &#124; tr a-z A-Z` |
| [`uniq`](terminal/uniq.md) | drop repeated lines (-c counts) | `sort words.txt &#124; uniq -c` |
| [`wc`](terminal/wc.md) | count lines, words and bytes | `wc -l notes.txt` |

#### git

| Command | What it does | For example |
|---|---|---|
| [`git`](terminal/git.md) | clone, pull, status and diff over GitHub's API | `git clone github.com/emkay-voice/ovos-skill-hello-example` |

#### OpenVoiceOS

| Command | What it does | For example |
|---|---|---|
| [`docs-community`](terminal/docs-community.md) (`docs-messages`, `docs-technical`) | where OpenVoiceOS' docs are | `docs-community` |
| [`journalctl`](terminal/journalctl.md) | the OVOS services' logs (-u one, -f follows) | `journalctl -u ovos-core` |
| [`ls-skills`](terminal/ls-skills.md) | the installed skills | `ls-skills` |
| [`ologs`](terminal/ologs.md) (`ovos-logs`) | the logs (-f keeps following) | `ologs` |
| [`ovos-commands`](terminal/ovos-commands.md) | what you can say to each skill | `ovos-commands` |
| [`ovos-config`](terminal/ovos-config.md) | show, get, set or check the settings | `ovos-config show` |
| [`ovos-listen`](terminal/ovos-listen.md) | listen, as after the wake word | `ovos-listen` |
| [`ovos-say-to`](terminal/ovos-say-to.md) | a sentence to the assistant, as if it were spoken | `ovos-say-to "what time is it"` |
| [`ovos-speak`](terminal/ovos-speak.md) | the assistant says it | `ovos-speak "Hello there"` |
| [`pip`](terminal/pip.md) | install or remove a package | `pip list` |
| [`python`](terminal/python.md) (`python3`) | a Python prompt in the OVOS that is running | `python` |
| [`why`](terminal/why.md) | why a skill didn't take a sentence | `why "hello" ovos-skill-hello-example.emkay-voice` |
| [`xray`](terminal/xray.md) | what happened with a question | `xray "what time is it"` |

#### The bus

| Command | What it does | For example |
|---|---|---|
| [`bus`](terminal/bus.md) | watch, listen to or send messages on the bus | `bus watch` |

#### What's going on

| Command | What it does | For example |
|---|---|---|
| [`cal`](terminal/cal.md) | a calendar | `cal` |
| [`date`](terminal/date.md) | the date and time | `date` |
| [`df`](terminal/df.md) | storage | `df` |
| [`dmesg`](terminal/dmesg.md) | how the machine started (-w keeps following) | `dmesg` |
| [`du`](terminal/du.md) | how much each folder takes | `du -sh *` |
| [`free`](terminal/free.md) (`mem`) | memory | `free -h` |
| [`hostname`](terminal/hostname.md) | the machine's name | `hostname` |
| [`kill`](terminal/kill.md) | stop a skill until the next start | `kill <skill>` |
| [`nproc`](terminal/nproc.md) | how many cores | `nproc` |
| [`ps`](terminal/ps.md) | what is running | `ps` |
| [`reboot`](terminal/reboot.md) | start the assistant again | `reboot` |
| [`systemctl`](terminal/systemctl.md) | the services | `systemctl status` |
| [`top`](terminal/top.md) | live: memory, the bus, the busiest messages | `top` |
| [`uname`](terminal/uname.md) | what it runs on (-a: everything) | `uname` |
| [`uptime`](terminal/uptime.md) | how long it has run | `uptime` |
| [`whoami`](terminal/whoami.md) | who you are | `whoami` |

#### The net

| Command | What it does | For example |
|---|---|---|
| [`curl`](terminal/curl.md) | fetch a web address | `curl -I https://emkay.ai` |
| [`discuss`](terminal/discuss.md) | a new GitHub discussion, filled in | `ologs &#124; discuss "How do I…"` |
| [`ip`](terminal/ip.md) (`ifconfig`) | the network | `ip` |
| [`issue`](terminal/issue.md) | a new GitHub issue, filled in | `emkay debug &#124; issue "It doesn't answer"` |
| [`open`](terminal/open.md) (`xdg-open`) | open an address in a new tab | `open emkay.ai` |
| [`pastebin`](terminal/pastebin.md) | put text on a pastebin and get a link | `emkay debug &#124; pastebin` |
| [`ping`](terminal/ping.md) | is a site reachable, and how fast | `ping github.com` |
| [`wget`](terminal/wget.md) | download a file | `wget https://emkay.ai/icon.png` |

#### Emkay

| Command | What it does | For example |
|---|---|---|
| [`emkay`](terminal/emkay.md) | Emkay's own: status, skills, diff, reset, export | `emkay status` |

#### The terminal

| Command | What it does | For example |
|---|---|---|
| `[` | check something (as test) | `if [ -d ~/hello ]; then echo cloned; fi` |
| [`alias`](terminal/alias.md) | a short name for a command | `alias ll='ls -l'` |
| [`autostart`](terminal/autostart.md) | run a script when the assistant starts | `autostart on` |
| [`break`](terminal/break.md) | leave a loop | `for f in *; do [ -d "$f" ] && break; done` |
| [`clear`](terminal/clear.md) | clear the screen | `clear` |
| [`continue`](terminal/continue.md) | on to the loop's next turn | `for i in $(seq 5); do [ $i = 3 ] && continue; echo $i; done` |
| [`env`](terminal/env.md) (`printenv`) | the variables | `env` |
| [`exit`](terminal/exit.md) (`logout`) | close the terminal | `exit` |
| [`export`](terminal/export.md) | set a variable | `export NAME=Emkay` |
| [`false`](terminal/false.md) | fail (exit status 1) | `false &#124;&#124; echo it failed` |
| [`help`](terminal/help.md) (`ovos-help`) | show the commands | `help` |
| [`history`](terminal/history.md) | the commands typed before | `history` |
| [`local`](terminal/local.md) | a variable in a function | `greet() { local who=$1; echo "hi $who"; }` |
| [`man`](terminal/man.md) | help for a command | `man ls` |
| [`read`](terminal/read.md) | read a line into a variable | `read -p 'Your name? ' name; echo "Hi $name"` |
| [`return`](terminal/return.md) | leave a function | `is_big() { [ $1 -gt 10 ]; return; }` |
| [`set`](terminal/set.md) | show the variables | `set &#124; grep HOME` |
| [`sh`](terminal/sh.md) (`bash`) | run a script (cd and export in it don't stay) | `sh my-script.sh` |
| [`shift`](terminal/shift.md) | move the script's arguments one on | `shift; echo "the rest: $@"` |
| [`sleep`](terminal/sleep.md) | wait a while | `sleep 5` |
| [`source`](terminal/source.md) (`.`) | run a script here (cd, export and alias stay) | `source ~/.emkayrc` |
| [`test`](terminal/test.md) | check something: a file, a word, a number | `test -f notes.txt && echo there` |
| [`time`](terminal/time.md) | how long a command takes | `time ls -R /opt/emkay/skills` |
| [`true`](terminal/true.md) | succeed (exit status 0) | `while true; do date; sleep 1; done` |
| [`unalias`](terminal/unalias.md) | remove a short name | `unalias ll` |
| [`unset`](terminal/unset.md) | remove a variable | `unset NAME` |
| [`watch`](terminal/watch.md) | run a command again and again | `watch -n 5 emkay status` |
| [`which`](terminal/which.md) (`type`) | what a command is | `which ls` |

#### Just for fun

| Command | What it does | For example |
|---|---|---|
| [`cowsay`](terminal/cowsay.md) (`emkaysay`) | Emkay says it | `cowsay Hello` |
| [`fortune`](terminal/fortune.md) | a saying | `fortune` |
| [`sl`](terminal/sl.md) | Emkay drives by | `sl` |

<!-- /commands -->

A few of them, a little closer:

- **OpenVoiceOS' own tools, as on raspOVOS** – `ovos-say-to "what time is it"`
  gives the assistant a sentence as if you had said it, and shows which skill
  answered and what it said. `ovos-config get lang`, `ologs -f`, `ls-skills`,
  `ovos-commands` – the commands an OVOS developer already knows.
- **The bus** – `bus watch` follows what happens in plain words; `bus listen`
  shows the raw messages, `bus emit` sends one ([chapter 2](02-openvoiceos.md)).
- **Seeing what's going on** – `df`, `free`, `top`, `ps`, `uptime`. In a
  browser they tell what *Emkay* has: the storage the browser gives it, the
  memory Python may use, the services and skills in its worker – not the PC's.
- **`python`** – a Python prompt inside the running assistant, with `bus`,
  `config` and `skills` ready.
- **From the log to an issue** – `emkay debug` gathers what someone helping you
  needs and takes out what was said to Emkay, keys and addresses;
  `emkay debug | issue "…"` opens a GitHub issue filled in with it, and
  `discuss` does the same in Emkay's discussions. You read it and post it
  yourself – the terminal never sends anything on its own. For a chat or a
  forum, `emkay debug | pastebin` puts it on paste.gg – cleaned the same way,
  asked first, gone after 7 days – and puts the link on the clipboard.
- **The clipboard and your files** – `clip` and `paste`, `download`, `upload`,
  and `mount -p` (or `myfolder`), which puts a real folder from your computer
  under `/mnt`; `umount` takes it away again.
- **An almost real system** – `cat /etc/os-release`, `/proc/meminfo`,
  `uname -a`, `mount` (what is mounted), `dmesg` (how Emkay started) and
  `journalctl -u ovos-core -f`: OVOS' logs are in `~/.local/state/mycroft`,
  where they are on any OVOS.
- **Programs you install** – `pip install ovos-tui-client`, then `ovos-tui`:
  a program a package installs is a command, and a Textual app gets the whole
  window.
- **Scripts** – as sh has them: `if`, `for`, `while`, `case`, functions,
  `$( … )` and `$(( … ))`, `test` and `[ … ]`. `chmod +x hello.sh` and
  `./hello.sh` runs one; `sh`, `source`, `~/.emkayrc` when the terminal opens,
  and `autostart`, a script of your own each time the assistant starts.

<img src="../images/pictures/terminal-say-to.svg" alt="ovos-say-to &quot;what time is it&quot;: the skill that answered and what it said, then emkay status" width="640">

<img src="../images/pictures/terminal-top.svg" alt="top: memory, the bus and the busiest messages, live" width="640">

## What happened with that question? – xray

`xray` is *What happened?* from the menu ([chapter 4](04-menus.md)), in the
terminal: what was heard, which skill took it and how, what it said, and how
long each step took.

<img src="../images/pictures/terminal-xray.svg" alt="xray: “what time is it”, taken by the date-and-time skill's intent, what it said, and done" width="640">

```
xray                         # the last question
xray "what time is it"       # ask it, and see
xray -n 5                    # the last five
xray -f                      # follow live, while you talk to Emkay
xray why "hello" <skill>     # why didn't my skill take it?
xray test <skill>            # its golden utterances – only the ones that go wrong
cat sentences.txt | xray     # one line per sentence: sentence, skill, verdict
xray | issue "…"             # straight into an issue
```

`why` answers in plain words: the skill took it, took it with another of its
intents, or *another skill* took it – or nobody did. It uses the same judge as
Emkay's own routing test ([ovos-routing-judge](https://github.com/emkay-voice/ovos-routing-judge)),
so what you see in the terminal is what the test will say
([chapter 14](14-making-skills.md)).

## Changing a skill

The terminal is made for this: find something, change it, hear the difference.

```
cd /opt/emkay/skills/ovos-skill-hello-example.emkay-voice
grep -r "Hello" locale/en-us
nano locale/en-us/hello.dialog          # change the answer, Ctrl+S, Ctrl+X
emkay skills reload ovos-skill-hello-example.emkay-voice
ovos-say-to "hello"                      # it answers with your words
emkay diff                               # what you have changed
```

<img src="../images/pictures/terminal-nano.svg" alt="nano with a skill's file open, coloured, and its keys at the bottom" width="640">

The skills that come with Emkay are read-only, so your edits are kept in an
**overlay** of their own (`~/.local/share/emkay-terminal`) and laid back over the
skill each time Emkay starts. They survive an update of Emkay – but when the
skill itself gets a new version, an edit isn't laid over it; the welcome says
so instead, so nothing breaks. `emkay reset` takes your edits away, and
`emkay export <skill>` saves the skill with them as a zip, ready to become a
pull request.

A skill from GitHub works the same way: `git clone github.com/owner/repo`,
change it, `emkay skills load .`.

### Settings files: mycroft.conf

`nano ~/.config/mycroft/mycroft.conf` changes your own settings. They are
kept like everything in `~/.config`, so they are still there after a restart.
JSON is easy to break with a missing comma, so nano checks the file when you
save it: it says where the problem is in plain words, goes there and asks
before saving it anyway. **Alt+Y** shows the file as YAML, which is easier to
type, and **Alt+J** shows it as JSON again – it is always saved as JSON.
`ovos-config check` checks every layer of mycroft.conf. Should a broken file
slip through anyway, Emkay keeps it as `mycroft.conf.broken` and tells you,
instead of writing over it.

## Making your own commands

A skill or plugin can bring its own command – a debug view of what it is doing,
say. It points an entry point in the group `emkay.terminal.command` at a
function:

```toml
[project.entry-points."emkay.terminal.command"]
weather-debug = "my_weather_skill.terminal:weather_debug"
```

```python
def weather_debug(ctx, args):
    """show what the weather skill last fetched"""
    ctx.out("…\n")          # writes – down a pipe too
    return 0                # 0 is fine, anything else is an error
```

Its first doc line is what `help` shows, under *From plugins*. `ctx.fs` is the
terminal's files, `ctx.host.bus()` the bus. A command that fails to load never
stops the terminal.

## How it works

The terminal is one Python package that runs in three places. A **Session**
reads keys and writes a terminal stream (text with ANSI escape codes): the line
editor, the history, Tab, the parser for pipes and `>`, and the commands. What
is around it differs:

- **In Emkay** the Session runs in Emkay's worker, in Pyodide, next to
  OpenVoiceOS ([chapter 3](03-emkay-in-a-browser.md)). The page shows it with
  [xterm.js](https://xtermjs.org): keys go to the worker (`term_input`), and
  what the Session writes comes back as `term` messages. Things only a page
  can do – the clipboard, a new tab, a download, choosing files or a folder –
  the worker asks the page for.
- **In Emkay Code** VS Code's own terminal (a *pseudoterminal*) talks to the
  same Session over Emkay Code's bridge to the Emkay next to the code – no
  process on your computer, so it works in vscode.dev too.
- **On a real machine** `emkay-terminal` puts your own terminal in raw mode
  and feeds it the keys.

What the terminal asks about the OpenVoiceOS it runs in goes through a
**Host**: the bus, the logs, the skills' folders, the device, the services,
restarting, installing, the clipboard, opening a tab. On a real machine the
Host reads `/proc`, `systemctl` and the logs; in Emkay, `EmkayHost` answers
from the worker. Commands only ever ask the Host, which is why the same `df`
or `bus watch` works in all three places.

The **overlay** keeps an index of every file you changed: which package, which
version, the original, your edit. At start, before the skills load, Emkay lays
the edits back – copying a read-only package into `~/.local` first and putting
the copy first on Python's path. In Emkay, `~/.local` lives in the browser's
storage, so it is kept between visits.

**Keeping it true**: the command list above and the pictures are made from the
terminal itself – `python tools/terminal.py` in this repo runs
`python -m emkay_terminal.docs`, which writes the list from the same words as
`help` and `man`, and draws the pictures by running the terminal on a made-up
Emkay. When the terminal gets a command, run it again.
