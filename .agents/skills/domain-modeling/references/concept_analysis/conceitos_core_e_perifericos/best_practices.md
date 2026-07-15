# Core vs Peripheral — Best Practices

## Classify early, refine later

After the glossary exists, do a quick preliminary classification to steer work — perfection not required.

## Document why

Do not only tag Core. One line: *"Core because it coordinates checkout and holds critical business rules."*

## Align with experts quickly

Show the classified list: *"Agree with what we marked untouchable? Missing anything?"*

## Analyze core in dependency order

If `Item` only makes sense under `Order`, analyze `Order` first.

## Accept imperfection on peripherals

Peripheral `[?]` gaps can wait until the cores they serve are mature.

## Use classification for report ordering

Emit Core concepts first (alphabetically), then Peripheral (alphabetically). That matches analysis priority for readers.
