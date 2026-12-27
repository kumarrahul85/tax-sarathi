# tax-sarathi 🏇

**Sarathi** (सारथी): *charioteer*. Like Krishna guiding Arjuna, **you** drive your ITR filing on the portal while this skill rides along, guides and checks the screens. It never takes the reins: Submit, Pay and e-verify stay with you.

A [Claude Code skill](https://docs.claude.com/en/docs/claude-code/skills) for Indian residents with **foreign shares or accounts**, and for anyone who wants their portal screens checked while filing. It is an add-on to [**file-itr** by shivprime94](https://github.com/shivprime94/file-itr), which runs the return itself.

| Need | Where it comes from |
|---|---|
| ITR-1/2/3/4 workflow, regime choice, deductions, tax calculation | file-itr |
| Schedule FA, including CSV upload quirks | tax-sarathi |
| Schedule FSI and TR, Form 67 / Form 44 foreign tax credit | tax-sarathi |
| Answering a 143(1) demand: part payment, rectification, response | tax-sarathi |
| Claude checking each portal screen as you fill it | tax-sarathi |

The live check and part of the CSV notes come from real AY 2026-27 filings. The foreign-asset and tax-credit guides were compiled from official and published sources, then used in December 2026 for one revised ITR-2 with Form 67. The FAST-DS notes are a summary to check against the Department's FAQ. The demand guide comes from one case. The portal accepted the return, Form 67 and demand response, but **the Department has not yet processed them**.

## Install

1. Install file-itr by following [its instructions](https://github.com/shivprime94/file-itr).
2. Copy this skill into your Claude Code skills folder.

**Windows (PowerShell):**
```powershell
Copy-Item -Recurse skills\tax-sarathi "$env:USERPROFILE\.claude\skills\tax-sarathi"
```

**macOS / Linux:**
```bash
cp -r skills/tax-sarathi ~/.claude/skills/tax-sarathi
```

Start a new session. For the live portal check you also need Python with Playwright (no browser download; it attaches to your own Chrome):
```
pip install playwright
```

**Upgrading from 1.x:** delete the old `~/.claude/skills/indian-tax-calc` folder. Its calculator gave wrong figures.

## Usage

Ask Claude things like:

- *"I have US shares through an Indian app. What goes in Schedule FA?"*
- *"US tax was cut from my dividends. How do I claim it back?"*
- *"I got a 143(1) demand. Is it right, and how do I answer it?"*
- *"I'm filing ITR-2 now. Start a debug Chrome and check my screens."* Then say **"check"** at each screen.

## Security notes

- The debug Chrome uses a **separate profile** (`ChromeDebug`). Port 9222 has no password, so close that window when you finish.
- The screenshot it takes shows your PAN and income. Delete it afterwards.
- Claude only reads the portal. Submit, payment and e-verification stay with you.
- Never paste passwords, OTPs or full account numbers into the chat.

## Disclaimer

A personal tool for self-review, not professional tax advice. Rules are as checked on 29 November 2026 (portal notes: December 2026), mainly for AY 2026-27. Income from 1 April 2026 falls under the Income-tax Act, 2025: check current rules before relying on anything here. For anything non-trivial, consult a Chartered Accountant.

## Credits

- [shivprime94/file-itr](https://github.com/shivprime94/file-itr) (MIT): the filing workflow this builds on.
- [bagdeabhishek/prepare-india-tax-return](https://github.com/bagdeabhishek/prepare-india-tax-return) (MIT): parts of the foreign-asset and tax-credit guides. See [NOTICE.md](NOTICE.md).
- Built with [Claude Code](https://claude.com/claude-code) during a real family filing season.

## License

[MIT](LICENSE)
