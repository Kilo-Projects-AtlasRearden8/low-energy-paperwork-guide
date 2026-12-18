# Low-Energy Paperwork Guide

**A gentle, step-by-step manual for tackling mail, bills, forms, and filing — designed for low energy, ADHD brains, and zero shame.**

*Credit: Asdale Dynamics, LLC*

---

## Quick Start

### 1. View the Guide Online
Open `site/index.html` in any browser — no build step, no server needed.

```bash
# macOS
open site/index.html

# Linux
xdg-open site/index.html

# Windows
start site/index.html
```

### 2. Print the Labels & Tools
All printable assets are in the `labels/` folder as SVG files. Open in browser and print, or convert to PDF:

```bash
# Using Inkscape (free)
inkscape labels/container-labels.svg --export-type=pdf --export-filename=container-labels.pdf
inkscape labels/timer-cards.svg --export-type=pdf --export-filename=timer-cards.pdf
inkscape labels/weekly-checklist.svg --export-type=pdf --export-filename=weekly-checklist.pdf
inkscape labels/mystery-sticky.svg --export-type=pdf --export-filename=mystery-sticky.pdf
inkscape labels/crisis-card.svg --export-type=pdf --export-filename=crisis-card.pdf

# Or use any SVG → PDF converter (browser print to PDF, CloudConvert, etc.)
```

### 3. Read the Full Documentation
- `docs/guide.md` — Complete manual (this guide in Markdown)
- `docs/quickref.md` — One-page quick reference card
- `docs/labels-guide.md` — Detailed printing & customization guide

### 4. Set Up Your Physical System (5 Minutes)
1. Print `container-labels.pdf` on regular paper
2. Cut along lines, tape to 6–8 containers (shoeboxes, baskets, trays)
3. Set up on kitchen table/counter with timer, pen, recycling/shred bins
4. **Done.** Sort today's mail in 5 minutes.

---

## What's Included

```
low-energy-paperwork-guide/
├── docs/
│   ├── guide.md           # Full manual (Markdown)
│   ├── quickref.md        # One-page quick reference
│   └── labels-guide.md    # Printing & customization guide
├── labels/
│   ├── container-labels.svg    # 8 sorting bin labels
│   ├── timer-cards.svg         # 6 micro-session reminder cards
│   ├── weekly-checklist.svg    # Reusable weekly checklist
│   ├── mystery-sticky.svg      # 12 decision sticky notes (3×3")
│   └── crisis-card.svg         # Emergency mode card (2 per sheet)
├── site/
│   └── index.html        # Static HTML site (works offline)
├── tests/
│   └── test_html.py      # HTML validation test
├── LICENSE               # MIT License
├── README.md             # This file
└── idea.md               # Quality gate decision record
```

---

## The System in 30 Seconds

| Frequency | Duration | Action |
|-----------|----------|--------|
| **Daily** | 5 min | Sort mail into 8 labeled bins (one piece at a time) |
| **Weekly** | 20 min | Pay bills, do one next step per action item, file, shred, celebrate |
| **Annually** | 30 min | Archive old folders, make fresh ones, shred expired docs |

**No apps. No accounts. No subscriptions. Just paper, containers, and a timer.**

---

## Who This Is For

- Adults with ADHD/executive dysfunction who let mail pile up until crisis
- Anyone with low energy, chronic illness, or burnout who finds paperwork overwhelming
- People who've tried "inbox zero," color-coded filing, or weekend marathons and failed
- Renters/homeowners managing their own bills, insurance, taxes, medical paperwork
- **Not for:** People who want a digital-first, app-based, or complex tagging system

---

## Why This Works (When Others Don't)

| Typical Advice | This Guide |
|----------------|------------|
| "Touch it once" — requires instant decisions | **Zero decisions** — labels decide for you |
| "Process to zero" — requires 30+ min focus | **5-minute hard stop** — timer dings, you're done |
| "Digitize everything" — requires scanner/app/setup | **Physical first** — touch paper, build habit, digitize later (or never) |
| "Color-code by category" — 12+ categories | **8 categories max** — covers 99% of household mail |
| "Shame yourself into consistency" | **Zero shame** — "you're not behind, you're catching up" |

---

## Accessibility

- **Visual:** Icons + text (not color-only), 18pt+ fonts, high contrast, printable in grayscale
- **Motor:** Any containers work (boxes, bags, piles), voice-activated timers, one-handed sorting
- **Cognitive:** One decision per tool, visual cues > text, permission language throughout
- **Print-free:** Every tool has a handwritten equivalent documented in `docs/labels-guide.md`

---

## Customization

The system is yours to adapt:
- **Merge categories** if 8 feels like too many
- **Split categories** if one overflows (e.g., separate TAX from MONEY)
- **Add household-specific** bins (PETS, KIDS, WORK)
- **Swap language** — "TRASH" → "GO AWAY", "ACTION NEEDED" → "DO IT", etc.
- **Color-code your way** — colored tape, folders, sticky notes

See `docs/labels-guide.md` for full customization guide.

---

## License

MIT License — see `LICENSE` file.

**Copyright (c) 2026 Asdale Dynamics, LLC**

You are free to use, modify, distribute, sell prints, and adapt this work. Credit Asdale Dynamics, LLC in derived works.

---

## About Asdale Dynamics, LLC

Founded October 2026 in Indiana by Dylan Asdale (registered nurse turned AI author). Focus: beginner-friendly AI education, books, guides, and practical tools. Author of *The Massive AI Manual* and hub site `dylanasdale.github.io` — explaining AI "like a friend would": plain English, step by step, never condescending.

This guide is part of the **Low-Energy Life Admin** series — practical, shame-free tools for everyday overhead.

---

## Support & Feedback

- **Issues:** Report bugs or suggestions via GitHub Issues
- **Questions:** Check `docs/` folder first — most answers are in `guide.md` or `labels-guide.md`
- **Customization help:** See `docs/labels-guide.md#customization-guide`

---

**You don't have to do it perfectly. You just have to do it 5 minutes at a time.**