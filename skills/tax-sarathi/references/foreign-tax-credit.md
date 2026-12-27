# Foreign income and foreign tax credit

Checked 29 November 2026. For residents.

## Order of work

1. Report the **gross** income under its own head (Schedule OS or CG). Do not subtract foreign tax from it.
2. Schedule FSI.
3. Schedule TR.
4. Form 67 (for AY 2026-27), filed and e-verified before the return.

## Which form

| Income earned | Form | Rule |
|---|---|---|
| Up to 31 March 2026 (AY 2026-27 and earlier) | Form 67 | Rule 128, Income-tax Rules, 1962 |
| From 1 April 2026 (tax year 2026-27) | Form 44 | Rule 76, Income-tax Rules, 2026 |

## Deadlines

**Form 67.** Rule 128(9), as replaced by [Notification 100/2022](https://www.incometaxindia.gov.in/documents/20117/6507196/Notification_No_100_2022.pdf/c82fedf3-4215-c4fb-5808-b74aa688ac31): on or before the **end of the assessment year** (31 March 2027 for AY 2026-27), if the return was filed under section 139(1) or 139(4). For an updated return, on or before the date that return is filed.

(The notification was read as search excerpts; open it before relying on the exact wording.)

The portal's [Form 67 FAQ](https://www.incometax.gov.in/iec/foportal/help/statutory-forms/popular-form/form67-faq) still shows the older wording (before the original due date), and many copies of Rule 128 online are the 2016 text. Filing Form 67 before the return satisfies both. The FAQ also says no CA certificate is needed.

**Form 44.** From the Department's [guidance note](https://www.incometaxindia.gov.in/documents/d/guest/fn-44) and [FAQ](https://www.incometaxindia.gov.in/documents/d/guest/form-44-45-faqs), read only as search excerpts, so open them before relying: within 12 months of the end of the tax year, if the return was filed in time (updated return: by its filing date). An accountant must verify it for a company, or where foreign tax for the year is Rs 1 lakh or more.

## Documents

Form 67, plus a statement of the foreign income and tax: from the foreign tax authority, from whoever deducted the tax, or signed by the taxpayer with proof of payment or deduction. For US shares: Form 1042-S, or the broker statement showing tax withheld.

## Limits on the credit (Rule 128)

- Worked out source by source and country by country: the **lower** of Indian tax on that income and the foreign tax paid.
- Foreign tax above the treaty rate is ignored.
- Sets off tax, surcharge and cess. Not interest, fees or penalties.
- None for foreign tax still under dispute.

## Conversion dates

Rate: State Bank of India TT buying rate. Income and credit have **different rate dates**, so keep separate columns.

| Figure | Rate on | Source |
|---|---|---|
| Foreign dividend (income) | last day of the month before it was declared, distributed or paid | Rule 115 |
| Capital gain | last day of the month before the transfer | Rule 115 |
| Other foreign interest, such as a bank account | 31 March of that financial year | Rule 115, other sources |
| Foreign tax (for credit) | last day of the month before it was paid or deducted | Rule 128 |
| Schedule FA values | investment date, peak date, 31 December | see `foreign-assets.md` |

For a capital gain, practitioners differ on whether to convert cost at the purchase-date rate or to work out the gain in foreign currency and convert once. If it changes the tax materially, show both and let the user decide with a chartered accountant.

## US shares

- US dividends: the [India–US treaty](https://www.irs.gov/pub/irs-trty/india.pdf), Article 10, caps US tax at 25% for an individual. Interest is under Article 11.
- Shares listed only abroad are not listed on a recognised stock exchange **in India**: long-term after **24 months** (section 2(42A)). Long-term gain 12.5% without indexation (section 112); short-term at slab rates. Sections 111A and 112A, and the Rs 1.25 lakh exemption, do not apply.

## Schedule FSI and TR

From the Department's [step-by-step guide](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/Step%20by%20Step%20Guide%20FA%20FSI.pdf):

- **FSI**, for each country and income head: country code (ISD code), taxpayer identification number there (passport number if none), income, tax paid abroad, Indian tax on that income, relief, section 90, 90A or 91, and the treaty article.
- **TR**, a summary by country: tax paid equals the FSI total of tax paid; relief equals the FSI total of relief.

## Revised return and Form 67 on the portal

Seen while drafting an AY 2026-27 ITR-2 and Form 67 in December 2026.

**Form 67** (e-File, Income Tax Forms, tab "Forms as per Income Tax Act 1961"; use the search box). Four parts: Part A, Part B, Attachments, Verification. Part A wants, per country, the income, the tax paid abroad, the Indian tax on that income, the treaty article and rate, and the credit claimed.

- Indian tax on the income = income x (total tax including surcharge and cess / total income).
- Cap the credit at the treaty rate and use the same rupee figure in Form 67, FSI and TR.
- Prepare one merged PDF of proof (working, 1042-S, statements). The 1042-S covers a calendar year, so add broker statements for January to March.

**Revised ITR-2** (section 139(5)). The draft does not copy the original return. Re-enter from the original and compare each schedule total:

- Regime falls back to **new**. If the original used the old regime, set "opting out" to Yes before anything else.
- "Do you hold foreign assets?" at the foot of Part B-TTI falls back to **No**. Set it to Yes.
- HRA exemption, 80C and 80D come up empty. 80C has its own schedule: add it from "Add More Schedules". The VI-A box is locked until then. Use "Skip Questions" after adding, so the wizard does not change filled data.
- The whole dividend lands in the first quarter column. Split it by payment date.
- Delete the empty "profit in lieu of salary" row, and unselect "Tax deferred on ESOP" unless the employer is an eligible start-up (section 80-IAC). Both block submission.
- FSI needs the foreign taxpayer number (or passport number), and table A2 needs the account number. The row does not save without them, and the user must type them: leave these two pages for last.
- Editing a schedule can un-confirm later ones. Reconfirm FSI, TR, FA and Part B-TTI at the end.

**If the original refund was already paid**, a revised return with a smaller refund means the difference goes back. The user can pay it as self-assessment tax before submitting, or wait for a demand. Show the amount; the user decides and pays.

## Check before submitting

- Foreign income in OS or CG equals foreign income in FSI.
- Foreign tax is the same in the working, FSI, TR and Form 67.
- Relief in Part B-TTI equals TR.
- Dividends have their quarter-wise break-up in Schedule OS (used for section 234C).
- If the portal refuses validation for want of Form 67, file Form 67 first.

Parts of this file are adapted from [prepare-india-tax-return](https://github.com/bagdeabhishek/prepare-india-tax-return) (MIT); see NOTICE.md in the repository.
