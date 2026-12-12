# xray

**xray** – what happened with a question

## SYNOPSIS

```
xray [-n N] [-f] [--json] ["sentence"] | why "sentence" <skill> | test [skill]
```

## DESCRIPTION

X-ray for a question: what was heard, which skill took it and how, what it said, and how long each step took. When you say something, the assistant first asks a skill that is waiting for an answer, then the surest intents, then the less sure ones, and last the fallbacks – xray shows which of them took it.

## OPTIONS

```
xray                 the last question
xray "what time is it"   ask it, and see
xray why "…" <skill>  why didn't my skill take it?
xray test [skill]    its golden utterances: only the ones that go wrong
xray -n 5 / -f / --json  the last five / live / for jq
```

## EXAMPLES

```
xray "what time is it"
xray
xray -n 5
xray why "hello" ovos-skill-hello-example.emkay-voice
xray test ovos-skill-hello-example.emkay-voice
cat sentences.txt | xray
xray | issue
```

## SEE ALSO

[ovos-say-to](ovos-say-to.md), [bus](bus.md), [ologs](ologs.md), [issue](issue.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man xray`
