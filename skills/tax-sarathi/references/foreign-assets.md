# Schedule FA (foreign assets)

Checked 29 November 2026. Unless marked otherwise, from the Income Tax Department's [step-by-step guide to FSI, TR and FA](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/Step%20by%20Step%20Guide%20FA%20FSI.pdf).

## Who must fill it

- Residents. Not needed for non-residents or "not ordinarily resident".
- Disclose as legal owner, beneficial owner or beneficiary. If both legal and beneficial owner, show "legal owner".
- ITR-1 and ITR-4 have no Schedule FA. Use ITR-2 or ITR-3.

## Which period

Everything held **at any time during the calendar year ending 31 December**. For AY 2026-27 that is 1 January to 31 December 2025. Something sold during that year still goes in.

Income is reported April to March, so FA totals will not match Schedule OS, FSI or CG. Do not force them to.

## Tables

| Table | What goes in | Main values |
|---|---|---|
| A1 | Foreign bank (depository) accounts | peak, closing, gross interest |
| A2 | Foreign broker (custodial) accounts | peak, closing, gross credits by type: interest, dividend, sale proceeds, other |
| A3 | Foreign shares and debt, each holding | initial value, peak, closing, gross credits, sale proceeds |
| A4 | Cash value insurance or annuity | surrender value, gross credits |
| B | Financial interest in a foreign entity | cost, income |
| C | Immovable property | cost, income |
| D | Other capital assets | cost, income |
| E | Signing authority not covered in A1 to D | peak or cost |
| F | Foreign trusts (trustee, beneficiary, settlor) | income |
| G | Other foreign-source income | amount |

One US broker usually means a row in A2 for the account and rows in A3 for the shares inside it, plus A1 if it has a bank-type cash sweep. Showing the same money in two tables does not tax it twice.

Where Schedule AL applies, foreign assets are reported there too.

## Rupee conversion

Use the State Bank of India telegraphic transfer (TT) buying rate on the relevant date: investment date (initial value), peak date (peak value), 31 December (closing value). The guide names no separate date for income and sale proceeds: check the return instructions, and record the date and rate used for every figure.

## What to collect

- Broker statements from account opening, not just this year: acquisition dates and cost come from there.
- Each RSU vest and ESPP purchase is a separate lot.
- Peak value: check price x exchange rate x quantity for **every day** of the calendar year. Do not assume the closing value is the peak.
- If a date or cost cannot be found, tell the user. Do not fill in a guess without saying so.

## If something was left out earlier

- Fix the current year with a revised return while the window is open.
- Penalty (Black Money Act, [section 43](https://www.incometaxindia.gov.in/w/section-43-114)): Rs 10 lakh for failing to report a foreign asset or reporting it wrongly. From 1 October 2024 it does not apply to assets other than immovable property totalling Rs 20 lakh or less. The duty to disclose still applies below that. (Read as search excerpts; open the section before relying on it.)

### One-time disclosure scheme (FAST-DS 2026): closes 31 December 2026

From the Department's [Form 1 FAQ](https://www.incometax.gov.in/iec/foportal/newdownloads/form1/of%20fast-ds-faq). **After 31 December 2026, ignore this section.**

| Situation | Limit (value of foreign assets) | Pay |
|---|---|---|
| Asset bought from already-taxed income, or while non-resident, but left out of the schedule | Rs 5 crore | flat Rs 1 lakh |
| Untaxed foreign income or unexplained asset | Rs 1 crore (assets plus income) | 60% of value or income |

Filling Form 1 (notes as of December 2026):

- Check the category from the returns actually filed: was the asset missing from the schedule, and was the income behind it taxed?
- One row per asset, using the earliest year it was missed.
- Attachments: one file per section, and ZIP files are rejected. Merge everything into a single PDF.
- Payment comes only after the Department issues Form 2. Then Form 3 with proof of payment, then the Department's Form 4. An unpaid declaration gives no protection.
- Income missing from the **current** year's return is a separate job: revised return plus Form 67.

The window opened on 16 August 2026 and takes Form 1 on the e-filing portal. Weigh it against the Rs 20 lakh penalty exemption above, and tell the user to take a chartered accountant's advice before paying: the payment is a legal step Claude should not decide for them.

## CSV upload (A2 and A3)

Seen working in a July 2026 filing:

- Header row must match the downloaded template word for word.
- Data rows unquoted, with no commas inside any field.
- Country column takes the bare code (`2` for USA, not `2 - UNITED STATES OF AMERICA`).
- Dates `YYYY-MM-DD`, even though the screen shows DD-MMM-YYYY.
- Save as `utf-8-sig` with CRLF line endings.

Reported by [prepare-india-tax-return](https://github.com/bagdeabhishek/prepare-india-tax-return), not tested here. Try these if rows are skipped:

- A3 has 12 fields. Remove the template's stray trailing comma.
- Column 1 is headed "Country/Region name" but wants a serial number (1, 2, 3); column 2 takes the country code.
- ZIP code of at most 8 characters.
- Listed entity written as `Company Name (TICKER)`; nature of entity `Company`.
- A2 status and credit-type values may be rejected by CSV; typing A2 by hand can be quicker.

Upload a one-row test file first. After the full upload, open several rows and check that dates, amounts and country came through unchanged. Template and portal behaviour change between years: download a fresh template.
