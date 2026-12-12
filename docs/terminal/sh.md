# sh

**sh** – run a script (cd and export in it don't stay)

Also: `bash`

## SYNOPSIS

```
sh <file> [arguments…] | sh -c "commands"
```

## DESCRIPTION

Runs a script: a file with commands, one per line, as if you typed them. Changes it makes to folders and variables don't stay afterwards.

## EXAMPLES

```
sh my-script.sh
sh greet.sh Emkay
```

## SEE ALSO

[source](source.md), [autostart](autostart.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man sh`
