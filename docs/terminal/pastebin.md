# pastebin

**pastebin** – put text on a pastebin and get a link

## SYNOPSIS

```
pastebin [-e 1h|1d|7d|30d] [-y] [--raw] [file] | --list | --delete <link>
```

## DESCRIPTION

Puts text – a log, emkay debug, a file – on the pastebin paste.gg and gives you a link to send to whoever helps you, on the clipboard too. It is cleaned first, as issue does: what was said to Emkay, keys, e-mails and IP addresses are taken out. Anyone with the link can read it, so it asks before it sends, and it is gone again after 7 days.

## OPTIONS

```
-e 1h|1d|7d|30d  gone again after that (default 7d)
-y              don't ask (for scripts)
--raw           send it as it is, not cleaned
--list          the ones you made, and when they go
--delete <link> take one away again
```

## EXAMPLES

```
emkay debug | pastebin
ologs -l error | pastebin -e 1d
pastebin notes.txt
pastebin --list
pastebin --delete https://paste.gg/p/anonymous/…
```

## SEE ALSO

[issue](issue.md), [discuss](discuss.md), [clip](clip.md), [ologs](ologs.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man pastebin`
