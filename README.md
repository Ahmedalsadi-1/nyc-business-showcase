<img src="./brand.svg" width="88" alt="">

# NYC business showcase

Browse [125 site concepts](https://ahmedalsadi-1.github.io/nyc-business-showcase/sites/) or open [field assignments](https://ahmedalsadi-1.github.io/nyc-business-showcase/reps/). Each concept has a local pitch kit. These are proposals. A business owner must approve the work before a concept becomes their website.

## Present a concept in KronOS

With Python 3.9+ in a checkout, search by business name and then open one result.

```sh
python3 showcase.py auto
python3 showcase.py 170th-auto-mechanic --open
```

A partial search prints matching slugs. A single match prints the public URL and local Markdown path. With `--open`, a connected `wsh` session opens the public site in a web widget and its pitch kit in a file view. Searches with multiple matches never open widgets. The search runs offline. The public preview needs network access.

## Preview and check

Run `python3 -m http.server 8000 --bind 127.0.0.1` from the project root and visit http://127.0.0.1:8000/sites/ to inspect local pages. Run `python3 -B -m unittest test_showcase` to check all 125 pairings and exercise the launcher with a simulated workspace.

## Field notes

- Read the [pitch plan](PITCH-DAY.md), [booking guide](BOOKING-GUIDE.md) and [inventory guide](INVENTORY-GUIDE.md) before presenting.
- Round two is preview-only. The launcher pairs entries under sites/ with pitch-kits/ and excludes round-two/.
- Visit notes stay in the worker's browser. They do not synchronize. Inventory samples are labeled and assignment links are snapshots.

GitHub Pages publishes the root of main. Keep private campaign source, inventory keys and customer data outside this public snapshot. The Python helper is a local CLI. GitHub Pages serves static files only.
