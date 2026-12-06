# Test results

Twenty-four static inspections of the three page builds passed. Twelve additional checks passed in the local Chrome preview. Every acceptance criterion is represented in tests.csv.

The browser smoke suite checked all three language controls, a 375 px test frame in each locale, preservation of the Projects anchor, six navigation links, the pink theme and a missing-page response. The first width assertion compared the full frame width with the page content width including the effect of a vertical scrollbar. The corrected test compares scrollWidth against clientWidth and checks the frame width separately. Chrome results are saved in docs/evidence/browser-results.json. To run browser.html locally, serve the website directory and place a temporary copy of the harness at the preview root.

Three hosted checks passed over HTTPS in Chrome on 6 December 2026. They verified the three language buttons, the eight sections, the pink style and preservation of the Projects fragment. See live-browser-results.json. Independent peer testing, keyboard interaction and additional browser coverage are pending. The Teams destination is checked as HTTPS in markup. The external sign-in experience was outside the preview checks. The website has no visitor data collection form.
