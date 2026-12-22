# Harbourlight Logistics — KQL practice lab

Companion lab for **KQL for SOC Analysts** by Adam Ward.

You are the newest analyst in the security team at Harbourlight Logistics, a (completely fictional) UK delivery company. Thirty days of their security logs are waiting for you, and somewhere inside them is a real intrusion. This repo holds everything you need to load that data into your own free practice cluster in about a minute.

## What's here

| File | What it is |
| --- | --- |
| `setup.kql` | Paste into Azure Data Explorer and press **Run**. It builds every table, the answer checker and your score. |
| `hunts.kql` | The saved hunts from Chapter 9 (`SprayHunt`, `IpSweep`). Run each function once. |
| `detections.kql` | The eight detection rules from Chapter 16. Paste it all, select all, press **Run**. |
| `hunting-library.kql` | The 100 hunting queries from Chapter 17. Put your cursor in one and press **Run**. |
| `data/*.csv` | The 11 log tables (about 126,000 rows) |
| `generator/` | The Python scripts that created the data. The fixed seed means everyone gets identical rows. |

## Quick start

1. Go to **dataexplorer.azure.com** and sign in with any free Microsoft account.
2. Open **My cluster** and select **Create cluster**. No credit card is needed.
3. Create a database called `Harbourlight`.
4. Paste the whole of `setup.kql` into the query window, select all of it, then press **Run**. It's safe to run again at any time, and your score is kept.
5. Check that it worked by running `SigninLogs | count`. You should see **8237**.

## Is any of this real?

No. All the names are invented. The company domain is `harbourlight.example`, which is reserved for documentation (RFC 2606). Every public IP address comes from the ranges set aside for documentation (RFC 5737).

## Licence

Data and scripts: MIT. The book's text is © Adam Ward.
