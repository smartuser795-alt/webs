# Pixel Media — agency site

Static landing page for Pixel Media (Meta ad agency + site development). No build step,
no dependencies. Open `index.html` or serve the folder:

```bash
python3 -m http.server 8000 --directory pixel-media-site
```

## Files

| File | What's in it |
|---|---|
| `index.html` | Page markup. Logo is inline SVG — no image file needed. |
| `styles.css` | All styles. Design tokens are the `:root` block at the top. |
| `script.js` | Campaign data, the sortable proof table, the hero animation, form validation. |
| `assets/` | Drop your Ads Manager screenshots here (see below). |

## Adding your Ads Manager screenshots

The page already shows your campaign data as a live, sortable HTML table, so it works
with an empty `assets/` folder. To *also* show the raw exports, save the three
screenshots with these exact names:

```
assets/proof-leads.png      # the 8-campaign view, cost per lead column
assets/proof-account.png    # the 78-campaign view, reach / frequency / spend
assets/proof-reach.png      # the 78-campaign view sorted by results
```

The "Exports from Ads Manager" block stays hidden while those files are missing and
appears on its own once they exist — any file you don't add is skipped individually.
Compress them first (WebP or PNG under ~300 KB each); they're wide tables, so legibility
matters more than resolution.

## Editing the numbers

All campaign figures live in one place — the `DATA` object at the top of `script.js`:

```js
{ name:'CAP BOT', res:508, unit:'Leads (Form)', cpr:49.66, reach:39932, spend:25228.21 }
```

`res` is the Results column, `cpr` is Cost per result, `spend` is Amount spent. The
cheapest `cpr` in each objective is highlighted green automatically. The four headline
figures in the hero strip are hardcoded in `index.html` — update them there if the data
changes.

## Design tokens

```
--ink        #0A1020   text, dark sections
--canvas     #F4F7FC   page background
--brand      #1D6FF2   from the logo
--brand-deep #10357F   logo gradient end
--live       #12B76A   the "Delivery: On" green
--signal     #F5A524   reserved for attention states
```

Type: **Archivo** (display, variable width axis) / **Instrument Sans** (body) /
**IBM Plex Mono** (all figures and labels). Loaded from Google Fonts.

## Two things to change before publishing

1. **The form doesn't submit anywhere.** It validates and shows a confirmation, but
   posts nothing. Wire it to your form handler (Formspree, Netlify Forms, or your own
   endpoint) in the submit handler at the bottom of `script.js`.
2. **Placeholder email.** `hello@pixelmedia.in` in the footer is invented — replace it.

## Notes on the copy

Client campaign names that carried return claims ("Monthly 65% Return on Investment",
"Todays Profit in Gold Jackpot", "Minimum investment Required $…") were left out of the
public table. Promoting specific return figures on a public page invites both a
compliance problem and a client-confidentiality one. The performance numbers those
campaigns produced are still counted in the totals.

The footer carries a plain past-performance disclaimer. Keep it.
