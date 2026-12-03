# Hanukkah Give Guide

Eight nights of giving for Sephardic Community Alliance. One cause each night, shown as a menorah whose lights fill with oil as donations come in. Donations are processed by Give Lively.

## How it works

One shared fund. Every gift goes to one Give Lively campaign, and the hanukkiah's lights fill as the total grows (each light is one eighth of the goal). The five stories below the form are a gift guide; there is nothing to pick.

## Editing

Open `index.html` and find `EDIT THIS PART`:

- `GOAL` is the shared goal.
- `ADDED` is money raised elsewhere to add to the total (for example Netanel's earlier campaign).
- `CAMPAIGN_URL` and `WIDGET` are the Give Lively campaign and its embed script.
- `PEOPLE` holds the five stories. Each has its own link, such as `hanukkahgiveguide.com/#lior`. Photos go in `photos/people/`.

## Total

`totals.json` holds `{"raised": <campaign total>}`, or set `TOTALS_SHEET` to a published Google Sheet cell with the total.
