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
| `services/` | Six generated service pages. **Do not edit these by hand** — run `build.py`. |
| `build.py` | Content + generator for the service pages and the nav. Edit content here. |
| `services.js` | The Services dropdown menu (loaded on every page). |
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

## Service pages

Six pages under `services/`, reachable from the Services dropdown in the nav:

| Page | Covers |
|---|---|
| `website-development.html` | Landing pages, ecommerce, corporate, cinematic |
| `web-app-development.html` | FX broker CRM, lead management, WhatsApp automation, crypto gateway |
| `crypto-payment-gateway.html` | Hosted checkout, reconciliation, webhooks |
| `meta-advertising.html` | Lead campaigns, awareness, creative, CAPI |
| `google-advertising.html` | Search, Performance Max, YouTube, conversion import |
| `ai-performance-marketing.html` | Creative volume, fatigue detection, budget signals |

**These are generated files.** Edit the `PAGES` dict in `build.py`, then:

```bash
python3 build.py
```

That rewrites all six pages and re-syncs the nav on `index.html`. Adding a service
means adding one entry to `NAV` and one to `PAGES` — the menu, the "other services"
list, and the page all follow.

### About the interface visuals

The screens on the service pages are **CSS mockups, not screenshots of delivered
client work.** They are built from `<div>`s and CSS in `build.py` (the `M` dict), so
they stay crisp at any zoom and add no image weight.

They are labelled as illustrative in the footer disclaimer on every service page.
Keep that wording. Presenting invented interfaces as real client systems is a
misrepresentation, and for a lead-gen agency selling to businesses it is the kind
of claim that is easy to check and expensive to get caught on. When you have real
client work you are permitted to show, replace the mockups with actual screenshots
and drop the disclaimer sentence.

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

## Three things to change before publishing

1. **The form doesn't submit anywhere.** It validates and shows a confirmation, but
   posts nothing. Wire it to your form handler (Formspree, Netlify Forms, or your own
   endpoint) in the submit handler at the bottom of `script.js`.
2. **Placeholder email.** `hello@pixelmedia.in` in the footer is invented — replace it.
3. **Service page claims.** Build timelines, stack choices and Lighthouse targets on the
   service pages are reasonable defaults, not measured commitments. Check each one
   against what you actually deliver before this goes live.

## Notes on the copy

Client campaign names that carried return claims ("Monthly 65% Return on Investment",
"Todays Profit in Gold Jackpot", "Minimum investment Required $…") were left out of the
public table. Promoting specific return figures on a public page invites both a
compliance problem and a client-confidentiality one. The performance numbers those
campaigns produced are still counted in the totals.

The footer carries a plain past-performance disclaimer. Keep it.
