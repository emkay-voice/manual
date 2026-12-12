# nano

**nano** – edit a file

Also: `edit`

## SYNOPSIS

```
nano [-Y python|json|yaml|markdown|shell|ovos|none] <file>
```

## DESCRIPTION

A small text editor in the terminal. Arrows move, you type as anywhere else, Ctrl+S saves and Ctrl+X closes. If you edit a skill's file, the terminal tells you how to reload the skill.

## OPTIONS

```
-Y python  pick the colours (none turns them off)
Ctrl+S saves, Ctrl+X exits, Ctrl+F searches, Ctrl+K cuts a line, Ctrl+U pastes it
```

## EXAMPLES

```
nano notes.txt
nano /opt/emkay/skills/<skill>/locale/en-us/hello.dialog
```

## SEE ALSO

[cat](cat.md), [emkay](emkay.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man nano`
