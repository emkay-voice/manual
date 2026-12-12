# emkay

**emkay** – Emkay's own: status, skills, diff, reset, export

## SYNOPSIS

```
emkay status | debug [--all] | skills [list|load <folder>|reload <skill>|enable|disable] | diff [what] | reset [what] | export <skill>
```

## DESCRIPTION

Emkay's own: status says what is running, skills lists and loads them, diff shows your own edits to skills, reset takes them away, debug gathers what someone helping you needs.

## OPTIONS

```
emkay status – what is running
emkay skills – the installed skills (also in /opt/emkay/skills)
emkay skills load <folder> – run a skill from a folder, without installing it
emkay skills reload <skill> – load it again after an edit
emkay skills enable/disable <skill>
emkay diff [skill|file] – what you have changed in installed skills
emkay reset [skill|file] – take your changes away again
emkay export <skill> – the skill with your changes, as a zip in ~/export
```

## EXAMPLES

```
emkay status
emkay skills
emkay diff
emkay debug
```

## SEE ALSO

[ologs](ologs.md), [nano](nano.md), [issue](issue.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man emkay`
