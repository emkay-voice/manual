# clip

**clip** – copy to the clipboard

Also: `clipboard`, `pbcopy`, `xclip`

## SYNOPSIS

```
clip [file…]  |  … | clip
```

## DESCRIPTION

Puts text on the clipboard, so you can paste it anywhere with Ctrl+V. Most often at the end of a pipe: ologs | clip.

## OPTIONS

```
ologs -l error | clip   a log onto the clipboard
clip notes.txt          a file
clip -p                 what is on it (also: paste)
Over ssh it lands on the clipboard of the machine you sit at.
```

## EXAMPLES

```
ologs -l error | clip
clip notes.txt
```

## SEE ALSO

[paste](paste.md), [issue](issue.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man clip`
