# read

**read** – read a line into a variable

## SYNOPSIS

```
read [-p prompt] NAME…
```

## DESCRIPTION

Reads a line – from the keyboard, or from a pipe – into a variable: read name, then $name. -p asks with a prompt.

## EXAMPLES

```
read -p 'Your name? ' name; echo "Hi $name"
echo yes | read answer
```

## SEE ALSO

[echo](echo.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man read`
