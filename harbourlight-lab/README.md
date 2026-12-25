# Harbourlight Logistics — KQL practice lab

Companion lab for **KQL for SOC Analysts** by Adam Ward.

You are the newest analyst in the security team at Harbourlight Logistics, a (completely fictional) UK delivery company. Thirty days of their security logs are waiting for you, and somewhere inside them is a real intrusion. This repo holds everything you need to load that data into your own free practice cluster in about a minute.

## What's here

| File | What it is |
| --- | --- |
| `setup.kql` | Paste into Azure Data Explorer and press **Run**. It builds every table, the answer checker and your score. |
| `chapter-queries.kql` | Every query from the book, chapter by chapter, so you never have to type a long one from the page. Put your cursor in one and press **Run**. |
| `hunts.kql` | The saved hunts from Chapter 9 (`SprayHunt`, `IpSweep`). Run each function once. |
| `detections.kql` | The eight detection rules from Chapter 16. Paste it all, select all, press **Run**. |
| `hunting-library.kql` | The 100 hunting queries from Chapter 17. Put your cursor in one and press **Run**. |
| `data/*.csv` | The 11 log tables (about 126,000 rows) |
| `generator/` | The Python scripts that created the data. The fixed seed means everyone gets identical rows. |

## Quick start

1. Go to **dataexplorer.azure.com** and sign in with a free Microsoft account. A personal account is best: some work and school accounts aren't allowed to create a free cluster.
2. Open **My cluster** and select **Create cluster**. No credit card is needed.
3. Create a database called `Harbourlight`.
4. Paste the whole of `setup.kql` into the query window, select all of it, then press **Run**. It's safe to run again at any time, and your score is kept.
5. Check that it worked by running `SigninLogs | count`. You should see **8237**.

## If something doesn't work

Most problems are fixed by running `setup.kql` again. Appendix D of the book covers the rest.

- **Your dates don't match the book's.** That's expected. Setup moves the whole month so it always ends within the past week. Day numbers, times, names and counts match the book; calendar dates don't.
- **Your dates look back to front.** Azure Data Explorer shows dates in your computer's format (12/2/2026 in the US, 02/12/2026 in the UK).
- **Queries with `ago()` find nothing.** The month has drifted into the past. Run `setup.kql` again to bring it forward.
- **"Forbidden (403)", or your cluster has gone.** Free clusters can be removed after a long gap. Create a new one and run setup again.
- **`IpSweep`, `SprayHunt` or a `Detect…` function doesn't exist.** Run `hunts.kql` or `detections.kql`.

## Known issues

None at the moment. If Microsoft changes the free cluster offer or the Azure Data Explorer screens, the current instructions will be here.

## Get in touch

Found a problem, or a mistake in the book? Open an issue on this repository (the **Issues** tab). Say which chapter or file, what you ran, and what you saw.

## Is any of this real?

No. All the names are invented. The company domain is `harbourlight.example`, which is reserved for documentation (RFC 2606). Every public IP address comes from the ranges set aside for documentation (RFC 5737).

## Licence

Data and scripts: MIT. The book's text is © Adam Ward.
