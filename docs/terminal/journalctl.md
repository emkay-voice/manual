# journalctl

**journalctl** – the OVOS services' logs (-u one, -f follows)

## SYNOPSIS

```
journalctl [-u service] [-f] [-n lines] [-p level]
```

## DESCRIPTION

Shows the logs of the OVOS services, as systemd's journalctl does: from ~/.local/state/mycroft, where OVOS keeps them. -u picks one service – skills, audio, voice … or its unit, like ovos-core – -f keeps following.

## OPTIONS

```
-u <service>   one service (skills, bus, audio, voice, gui, phal or ovos-core …)
-f             keep following (Ctrl+C stops)
-n <lines>     how many lines
-p <level>     err, warning, info or debug and worse
```

## EXAMPLES

```
journalctl -u ovos-core
journalctl -f
journalctl -p err -n 50
tail -f ~/.local/state/mycroft/skills.log
```

## SEE ALSO

[ologs](ologs.md), [dmesg](dmesg.md), [tail](tail.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man journalctl`
