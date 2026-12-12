# issue

**issue** – a new GitHub issue, filled in

## SYNOPSIS

```
issue [repo|skill] ["title"]  |  … | issue …  |  issue --list
```

## DESCRIPTION

Opens a new GitHub issue – a bug report – filled in with what you pipe into it, such as a log. You read it and press Submit yourself.

## OPTIONS

```
ologs -l error | issue "It fails"
emkay debug | issue emkay-voice/emkay "It fails"
issue my-skill.author     a skill's own repo
issue <Tab>               emkay-voice's repos
You read it and press Submit yourself – nothing is sent from here.
```

## EXAMPLES

```
emkay debug | issue "It doesn't answer"
issue --list
```

## SEE ALSO

[discuss](discuss.md), [emkay](emkay.md), [clip](clip.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man issue`
