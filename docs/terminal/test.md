# test

**test** – check something: a file, a word, a number

## SYNOPSIS

```
test EXPRESSION   (also [ EXPRESSION ])
```

## DESCRIPTION

Checks something and answers with its exit status, for if and &&: -f a file, -d a folder, -e there at all, -z empty, = the same words, -eq -lt -gt numbers. [ … ] is the same.

## EXAMPLES

```
test -f notes.txt && echo there
[ "$n" -gt 3 ] && echo big
```

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man test`
