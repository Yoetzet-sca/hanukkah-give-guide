# Hanukkah Give Guide

Eight nights of giving for Sephardic Community Alliance. One cause each night, shown as a menorah whose lights fill with oil as donations come in. Donations are processed by Give Lively.

## Files

- `index.html` is the whole site: layout, styles and script in one file.
- `sca-logo.png` is the SCA logo.
- `reminders.ics` is the calendar file behind "Add to calendar": one reminder per night, linking to that night.
- `story-night-1.png` and `story-all.png` are the vertical pictures offered under "Instagram Story".
- `kotel.jpg` (to be added) is the header photo of the hanukkiah at the Kotel.
- `promo/hanukkiah.png` and `promo/lights-night-1.png` are the row of lights on a transparent background, for Instagram promos.
- `share.png` is the picture shown when the site link is pasted into WhatsApp, Instagram or a text.
- `HOW-TO-GO-LIVE.txt` is the launch checklist.

## Editing the nights

Open `index.html` and find `EDIT THIS PART`. Each night has:

| Field | What it is |
| --- | --- |
| `title`, `blurb` | Cause name and a one-line summary |
| `story` | Full story, one entry per paragraph |
| `image` | Campaign picture (a file in this folder, or a picture address) |
| `goal` | That night's goal in dollars |
| `url` | Give Lively campaign page |
| `widget` | Script address from that campaign's Give Lively embed code |

Each night opens at 8am Eastern on its date (`OPEN_HOUR`). Earlier nights stay open.

## Live totals

Set `TOTALS_SHEET` to the "Publish to web" CSV link of a Google Sheet tab with two columns: night number (1 to 8) and amount raised. The page re-reads it every five minutes. With no link set, the page shows sample numbers and a preview bar.

## Hosting

The site is static. On GitHub Pages: Settings, Pages, deploy from the `main` branch root, then add the custom domain.

## Links for each night

Each night has its own link, for example `https://hanukkahgiveguide.com/#night-3`. Use it in that day's post so people land on that cause.

## Give to all 8 causes

The shamash opens one gift shared across all eight causes. It needs its own Give Lively campaign: put its page and embed script in `ALL` in `index.html`, and set that campaign's suggested amounts to 144, 288, 416, 808 and 1440. In the totals sheet, add a row whose first column says `all` with the amount given to that campaign; the page credits one eighth to each night.
