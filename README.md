# tax-sarathi 🏇

**Sarathi** (सारथी) — *charioteer*. Like Krishna guiding Arjuna: **you** drive your ITR filing on the portal; this skill rides along, guides, and verifies every screen before you commit. It never touches the reins — Submit, Pay, and e-verify stay with you.

A [Claude Code skill](https://docs.claude.com/en/docs/claude-code/skills) for Indian income tax & ITR filing (the installed skill is named `indian-tax-calc`) that teaches Claude to:

- **Calculate Indian taxes for FY 2025-26** — income tax under old & new regimes, STCG/LTCG on equity, F&O business income, advance tax, with 87A rebate and marginal-relief awareness.
- **Watch your ITR filing live** — the standout feature. While *you* fill your return on [eportal.incometax.gov.in](https://eportal.incometax.gov.in), Claude attaches read-only to your Chrome tab (Playwright over CDP) and verifies every screen against the computed return: prefilled figures vs AIS/TIS, tax computation, challan credit, validation errors. You keep full control — Claude never clicks Submit, Pay, or e-verify.
- **Handle the portal's sharp edges** — Schedule FA (foreign assets) CSV-upload format quirks, reverse-engineering validation rules from the portal's Angular JS chunks, Category-A defect diagnosis, schedule-enablement gotchas.

Battle-tested on four real AY2026-27 returns (ITR-1 and ITR-2), including Schedule FA with US stocks, Form 67 foreign tax credit, and capital-loss carry-forward.

## Install

Copy the skill folder into your Claude Code skills directory:

**Windows (PowerShell):**
```powershell
Copy-Item -Recurse skills\indian-tax-calc "$env:USERPROFILE\.claude\skills\indian-tax-calc"
```

**macOS / Linux:**
```bash
cp -r skills/indian-tax-calc ~/.claude/skills/indian-tax-calc
```

Restart Claude Code (or start a new session); the skill auto-triggers on Indian tax questions.

For live portal verification you also need Python with Playwright (no browser download required — it attaches to your own Chrome):
```
pip install playwright
```

## Usage

Ask Claude things like:

- *"How much tax on ₹18 lakh salary, new regime?"*
- *"Compare old vs new regime for me — ₹1.5L 80C, ₹50K NPS, ₹2L home-loan interest"*
- *"I'm filing my ITR-2 on the portal — fire up a debug Chrome and verify my screens as I go"* — then just say **"check"** at each screen.

The live-verification workflow: Claude launches a separate debug Chrome profile, you log in and fill the return yourself, and every time you say "check", Claude screenshots the tab, reads the visible figures, and flags anything that doesn't reconcile — before you hit Submit.

## Companion skill

For a full guided ITR-1/2/3/4 filing workflow (regime selection, deduction checklists, income reconciliation), install [**file-itr** by shivprime94](https://github.com/shivprime94/file-itr) alongside this one. The two are complementary: file-itr covers the end-to-end filing process; this skill adds live portal verification and Schedule FA / Form 67 (foreign assets & foreign tax credit) coverage that file-itr doesn't have.

## Security notes

- The debug Chrome uses a **separate profile** (`ChromeDebug`) so your everyday browser is untouched. CDP port 9222 has no authentication — close the debug window as soon as you're done filing.
- Claude's role is strictly **read-only verification**. Submit, payment, and e-verification stay with you.
- Never paste passwords, OTPs, or full account numbers into the chat.

## Disclaimer

This is a personal tool for estimation and self-review, not professional tax advice. Rates are for FY 2025-26 (AY 2026-27) per Budget 2025 — verify against the current Income-tax Act before relying on them. For anything non-trivial, consult a Chartered Accountant.

## Credits

- [shivprime94/file-itr](https://github.com/shivprime94/file-itr) (MIT) — the companion filing-workflow skill that inspired publishing this one.
- Built with [Claude Code](https://claude.com/claude-code) during a real family filing season.

## License

[MIT](LICENSE)
