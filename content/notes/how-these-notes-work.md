---
title: "Start here: how these notes work"
date: 2026-12-26
description: "Each note holds one idea, links to the notes it leans on, and shows who links back. The graph is the map."
note: moc
wikinames: ["Start here", "How these notes work"]
tags: ["second brain"]
---

This is the second brain part of Almond Farm. The first topic is
[[Taylor × Shannon]]: organizations as information, feedback and control
systems. The rest of the site is
collections of things we build, play with and run. Notes are where ideas
live, small enough to link and reuse.

## Three kinds of note

- **Map of content:** lays out a topic and links its notes in a sensible
  order. Start with these.
- **Concept:** one idea. The title states it as a claim, the first line
  says it in one sentence, and the body gives the math and where it shows up.
- **Seed:** a half-formed idea, kept so it can grow into a concept.
- **Reference:** a table or list other notes lean on, like the
  [[cross-domain-translation-table|cross-domain translation table]].

## Linking

Write a page's title in double brackets and it becomes a link:
`[[Pfaff Creative 1467]]` gives [[Pfaff Creative 1467]]. It works for any
page on the site, not only notes, so [[Brain Lab]] and [[Hubs]] link too.

- `[[Title|other words]]` shows other words: [[Hubs|the cross-section threads]].
- `[[Title#Heading]]` jumps to a heading on that page.
- `[[file-name]]` works too, so `[[requisite-variety]]` gives [[requisite-variety]].
- A link to a note nobody has written yet shows dashed, like
  [[phase-margin|Phase margin]]. It also appears in the graph as a dashed dot, so
  gaps are easy to spot.

Every page lists the pages that link to it under **Linked from**, so links
work in both directions without writing them twice. Plain site links like
`[Sewing](/sewing/)` count too.

## Math

Notes render math. Display math goes between `$$` pairs or `\[ \]`, and
inline math between `\( \)`:

$$
\ddot{\mathbf{x}} = A\mathbf{x} + B\mathbf{u}
$$

A single dollar sign stays a dollar sign, so prices are safe.

## Playground pieces

A note can hold a small live demo. The first one is a tunable spring, in
[[Damping ratio decides whether a system rings, settles or crawls]]. Add one
to any note with `{{</* oscillator */>}}`.

## The graph

The [graph](/graph/) shows every page and note as a dot, sized by how many
links it has and coloured by collection. Each note also shows its own
neighbourhood at the bottom.

## Writing a new note

Make a file in `content/notes/`, or run `hugo new content/notes/my-idea.md`,
and fill in the front matter:

```yaml
title: "The claim, stated plainly"
description: "One-sentence thesis."
note: concept        # moc, concept, seed or reference
wikinames: ["Short name"]   # other names [[links]] can use
tags: ["systems"]
up: "[[taylor-shannon-moc]]" # optional: the map it belongs to
```

Everything here is public, like the rest of almondfarm.us.
