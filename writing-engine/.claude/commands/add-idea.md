---
description: Capture a writing idea to the backlog
---

# /add-idea

Quick capture of writing ideas for future content planning.

## Usage

```
/add-idea [idea title or description]
/add-idea                              # Will prompt for idea
```

## What This Does

1. Captures the idea title
2. Optionally adds tags and notes
3. Appends to `ideas/idea-backlog.md`
4. Confirms capture

## Examples

```
/add-idea How I use Claude for market sizing
/add-idea The myth of the 10x engineer in the AI era
/add-idea
```

## Output

Adds entry to `ideas/idea-backlog.md` in the "Not Started" section.

## Next Step

When ready to write: `/ideate-article` to explore angles for any idea in the backlog.
