# bus

**bus** – watch, listen to or send messages on the bus

## SYNOPSIS

```
bus watch | listen [-d] [type …] | emit <type> ['{json}']
```

## DESCRIPTION

The bus is how the parts of OVOS talk to each other. bus watch shows it in plain words: what was heard, which skill answered, what was said. listen shows the raw messages, emit sends one.

## OPTIONS

```
bus watch              what was heard, which intent, what was said
bus listen -d speak    the raw messages (-d only the data, * in types)
bus emit <type> '{…}'  send a message
```

## EXAMPLES

```
bus watch
bus listen speak
bus emit speak '{"utterance": "Hi"}'
```

## SEE ALSO

[ovos-say-to](ovos-say-to.md), [jq](jq.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man bus`
