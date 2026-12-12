# sed

**sed** – replace text (s/old/new/g)

## SYNOPSIS

```
sed [-i] [-E] 's/old/new/g' [file…]
```

## DESCRIPTION

Replaces text in each line: sed 's/Hello/Hi/' turns the first Hello on each line into Hi. -i changes the file itself.

## OPTIONS

```
's/a/b/'   replace the first on each line
's/a/b/g'  replace them all
-i         change the file itself
-E         ( ) | + without \
```

## EXAMPLES

```
sed 's/Hello/Hi/' hello.dialog
sed -i 's/Hello/Hi/g' hello.dialog
```

## SEE ALSO

[tr](tr.md), [grep](grep.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man sed`
