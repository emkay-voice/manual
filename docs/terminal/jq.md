# jq

**jq** – pick things out of JSON

## SYNOPSIS

```
jq [-r] [-c] filter [file…]
```

## DESCRIPTION

Picks things out of JSON – the format settings and bus messages are written in. jq .lang settings.json shows just the language.

## OPTIONS

```
.lang                one key
.skills[].id         every id in a list
select(.on == true)  only what matches
keys / length        the keys / how many
-r                   text without quotes
-c                   one line each
```

## EXAMPLES

```
jq .lang settings.json
bus listen speak | jq -r .data.utterance
```

## SEE ALSO

[bus](bus.md), [ovos-config](ovos-config.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man jq`
