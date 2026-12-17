# Retro Computer Store

[Open Retro Computer Store](https://coolcode.ca/retrocomputerstore/) · By Jeffrey Dyer

Shop vintage computers at documented Canadian and US prices. Browse Newfoundland newspaper ads, set a budget and adjust your order for inflation.

<!-- coolcode:guide -->
Start with the US$595 Commodore 64, add it to an imaginary order and change the spending limit. Try the Canadian shelf for The Bay’s VIC-20, Apple prices and two ads for the same Radio Shack Model 100. Each market uses its own annual CPI.
<!-- /coolcode:guide -->

## Sources and interpretation

Four Newfoundland newspaper issues in the Memorial University Digital Archives Initiative supply 14 Canadian offers. Each advert entry links to the original scan and uses the issue year. The 8K Model 100 pair shares catalogue number 26-3801. The reference shelf covers configurations from 1971–2007. Each record links to its price source, including the Computer History Museum timeline, IBM’s August 1981 press release (archived by DOS History), IBM History, the Stanford archive and Apple Newsroom. The dates identify the particular quote or configuration. Silhouettes are original CSS illustrations. The order contains at most one of each item. Source currencies stay separate. Each line rounds to cents after multiplying the historical price by the base index divided by the price-year index. Approximate source amounts carry through to the total. These are purchasing power estimates, with no resale or availability claims.

US data in web/data/cpi.json come from [BLS](https://download.bls.gov/pub/time.series/cu/cu.data.1.AllItems), series CUUR0000SA0, period M13. Canadian data in canada.json come from [Statistics Canada](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000501), vector v41693271, under the Statistics Canada Open Licence. Both are annual national all-items averages through 2025.

## Expand or customize

Add a unique id, name, quote year, existing CSS shape, original note, publisher, approximate flag (approx) and market-specific [number, source URL] pairs in web/data/machines.json. Verify the linked configuration. An optional further list holds additional [label, URL] references. Add a silhouette in web/style.css for a new shape. Update both country index files from the series above before changing the common base year in web/data/settings.json and the method note. Edit example, picks, currency and budget there. Historical prices require editorial verification and have no automatic import.

## Build, test and publish

Use Python 3.12 and Node 24. The ordinary build requires no network. Install browser test support once with `python3 -m pip install -r tests/browser-requirements.txt` and `python3 -m playwright install chromium`.

```sh
node --test tests/*.test.mjs
python3 -m unittest discover -s tests -v
python3 scripts/build.py
python3 tests/browser_smoke.py
python3 -m http.server 8000 --directory dist
```

Commit the reviewed inputs, source, tests, tool.json and this guide. Push main with GitHub Pages set to GitHub Actions. Verify the published link and source dates. In the CoolCode hub follow docs/tool-lifecycle.md, import the guide with `python3 scripts/sync_guides.py --with-manifests --tool retrocomputerstore`, regenerate README and check the catalogue, Worker and watchdog registrations. Assets stay project-relative. The final build adds the shared search navigation.

## Privacy

No account, ads or saved profiles. Controls run in the browser. A shared link can include selections in its fragment. The shared counter receives aggregate tool events without the entered values. The manuals link opens Manual Shelf, which sends the published model name to Internet Archive.

Search by a full name or an exact model code such as **C64**. Spaces and hyphens in that code are optional. The market and decade still apply.
