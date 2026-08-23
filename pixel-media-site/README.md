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

## Deploying to Hostinger (or any cPanel host)

Upload the contents of `public_html.zip` into `public_html/` and extract there.

**Delete `default.php` if it is present.** Hostinger drops that file into new
accounts, and because PHP sorts ahead of HTML in the default DirectoryIndex order,
Apache serves it instead of `index.html` — the site looks like it "isn't loading"
when in fact the placeholder is winning. The included `.htaccess` also forces
`index.html` first, but removing `default.php` is the real fix.

The `.htaccess` additionally enables gzip, sets cache headers, and allows
extension-less URLs (`/services/meta-advertising` works without `.html`).

## Images

| File | Used for | Size |
|---|---|---|
| `assets/logo.png` | Header logo (also `logo.webp`) | 11 KB |
| `assets/logo-large.png` | `og:image` for link previews | 147 KB |
| `favicon.png`, `apple-touch-icon.png` | Browser tab and iOS home screen | 6 / 27 KB |
| `assets/proof-*.png` + `.webp` | The three Ads Manager exports | ~80 KB each as WebP |

The Ads Manager screenshots are served through `<picture>`: browsers take the WebP
(~80 KB), and the PNG stays as a fallback. They came in at 1.2 MB each as raw PNG —
about 3.6 MB of the page load — so they were resized to 1500px wide and re-encoded.

## Adding or replacing Ads Manager screenshots

The page shows the campaign data as a live sortable table regardless, so it works
with an empty `assets/` folder. To *also* show raw exports, use these exact names
(spelling matters — a typo silently hides the image):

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
