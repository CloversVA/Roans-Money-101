# Fhaye's Money: working rules

The whole app is `index.html` (three profiles: Fhaye, Mae, Shared).

## Apply every instruction everywhere it fits
When the owner asks for a change in one place, apply it to every related place
in all three profiles (Fhaye, Mae, Shared): dashboards, Transactions, Expenses tabs,
Accounts, Who owes who, pending lists. Don't wait to be asked twice.

## Standing UI rules
- Dropdowns are labelled "Items" (or what they hold), never "3 items".
- Payments / who owes who / pending lists:
  - Always group by the account the money is sent to, with an **Items** dropdown,
    even when there is only one item.
  - Order (owner's sequence): solo expenses → solo loans → shared expenses →
    shared loans → what you receive from the other person.
  - The tick box is on the group card (ticks every item in it). Every item also
    gets its own mini tick, even when it is the only one (shared, Borrowed, loans).
    Proof ("📎 Add proof" / "📎 Mae’s proof") is ALWAYS on the individual items,
    never on the group card, even for a single item, in every list (solo, pays you,
    Shared Who owes who). Credit card bills (Maya, Shopee PayLater, credit cards) have
    the group tick AND a mini tick per item (owner's later request): ticking an item
    (S.cpi, key cik = "<bill month>|<card>|<item key>") takes it off the card's amount
    and "Still to pay" and out of the expenses account (billOut); the card reads
    "₱X paid · Pending", turns ✓ Paid when every item is ticked (sets S.paid), and
    unticking one item of a paid bill leaves the others ticked. The group tick still
    ticks/unticks the whole bill. Cash/debit "Paid when bought" stays without ticks.
  - Count later months when the user views them. Every list shows the items dated in
    the viewed period PLUS anything still unpaid from earlier months (owner's later
    request: carry unpaid over). Monthly views only (cryOn), from START on. Carried
    items and cards are marked in red "From Nov · unpaid" (cryTag) so they don't look
    like this month's; paid and "already paid until" items never carry. Applies to
    payCards (own card bills per unpaid month, Borrowed paybacks, loans), shDue
    (your shared shares), "<other> pays you", and Shared Who owes who (owList).
    Totals like "owes you" stay running; "Still to pay" includes carried items.
    Never add a "<other> will pay you · coming up" card (the owner rejected it).
  - Show the "📷 QR" button on every send-to group whose account has a saved QR
    (match names loosely: apostrophes, spaces, case).
- Nothing comes out of an account or goal until it is ticked paid (shared shares,
  gifts "from Gift savings", loans, card bills, Borrowed paybacks). Only "Paid when
  bought" cash/debit spends and Borrowed's initial withdrawal leave right away (the
  owner confirmed both exceptions).
- Paid things are obvious at a glance: green tint, green left edge, "✓ Paid" pill
  ("✓ All paid" on groups), in every theme. When a group or account row is all
  paid (including "Paid when bought" cash/debit rows), the OUTER card is green
  (tint + green left edge + pill) and the inner cards stay white with a "✓ Paid"
  pill and struck-through name (owner's GCash screenshot). Never strike through
  the main card's name; only inner items are struck.
- Ticks must change the numbers: "Still to pay" counts card bills (Shopee PayLater,
  Maya, subscriptions) and Borrowed paybacks, and ticking them lowers it. Borrowed
  rows are tickable (paid back from expenses). Cash/debit spends are "Paid when bought"
  (no tick). Unticking restores everything.
- Shopee PayLater first payment (plFirst): purchase date + 10 days; if that lands on
  or before the 5th, the first payment is that month's 15th, otherwise the next month's
  15th (Jan 2 → Jan 12 → Feb 15; Dec 24 → Jan 3 → Jan 15). The purchase date is stored
  on every installment (x.pd) and shown: plan card "Bought Jan 2, 2027 · Feb – Apr 2027",
  each month "· bought Jan 2, 2027", payment items "Installment · bought …". The plan's
  Edit has "Purchase date"; changing it moves the first due date.
- Shopee PayLater lists put the most recently added first (by id = when added): Expenses →
  Bills plans (plGroups) and the PayLater bill's Items in Payments (payCards).
- A PayLater month counts as paid (plPd) when its bill month is ticked (S.paid
  "<month>|Shopee PayLater"), its item is ticked (S.cpi), or in Shared when everyone who
  owes ticked it. Fully paid plans disappear from Expenses → Bills (owner: "just let them
  disappear like on dashboard payments", no Completed section); unticking brings them
  back. "₱X in installments" and "Next due" count unpaid months only. Paid months inside a
  plan's Installments dropdown are green (li.done: tint, "✓ Paid", struck name).
- Subscriptions have no "Skip months" option (owner removed it); old skipped months
  (s[4]) are ignored and count again. Only "Stop from <month>" / "Resume" stays (s[5]).
- Categories: every expense type keeps the category picked when adding (cash/debit,
  credit card, Shopee PayLater x.cat, Borrowed), and every edit form has a Category
  (catSel): spends, PayLater plans (all months) and single PayLater items, Borrowed.
  Subscriptions are always the "Subscription" category (owner's later request): no
  Category box when adding or editing one. Old PayLater without one fall back to Shopping.
- Installments: Edit and Delete only on the plan (main transaction). Monthly rows
  only get Open (in Transactions: "View plan").
- Shared savings never create a payment or anything owed (including starting
  balances). A deposit counts as whoever added it; "both" = each person's amount.
- If you have no share in a shared item, show it as "<other> pays you", never as
  a ₱0 expense of yours.
- Borrowed vs Loan (the owner's definition):
  - Borrowed = paid back from EXPENSES. The full amount leaves the chosen goal now;
    monthly paybacks count in the budget and Still to pay; each tick puts the money
    back into the goal. The Borrowed form has no "pay back from savings" option.
    "Borrow from savings" when an expense account is short also asks how many
    months to pay it back from expenses (not counted in the budget a second time).
  - Loan = paid from SAVINGS. The Loan form's "Where the money comes from" can be a
    lender/store or "🐷 Take the full amount from" another goal (lg = lender goal).
    Loans never touch the expenses budget.
  - Loan from a lender or store: also pick "Send payments to" (l.to). Options are
    the lenders already used (shared + solo loans, e.g. Tito’s Maribank) plus
    "✏️ Somewhere else…", which adds a new one. Payments group by that send-to
    account with the 📷 QR button.
- Loan down payment and plan (add and edit forms, solo and Shared): "Down payment
  (₱, optional)" becomes its own payment on the purchase date (pay.dp, id lid+900,
  "<name> (down payment)"), ticked like the others. The rest is split by the plan:
  1/6/12/24 months, "📅 I choose the number of months" (monthly = rest ÷ months) or
  "💵 I choose the monthly amount" (months = rest ÷ amount, last one smaller; l.pm).
  Stored as l.dp / l.pm. A live line under the form shows the result. Loan rows read
  "💵 ₱5,000 down · Monthly Jan – Jun 2027".
- QR codes for accounts that are neither Fhaye’s nor Mae’s (lenders) are uploaded
  in Shared → Loans ("📷 QR codes for other accounts") and stored in the shared doc.
- "Already paid until <month>" / "already paid my share in full" (shared loans: your
  settings S.shPu/S.shPuK; solo loans: l.pu) marks those months paid but NOTHING comes
  out of any account or goal for them, and the other person doesn't receive or get
  alerted for them. Only ticks after that range move money.
- Warn before anything would make a goal negative (adds and edits of Borrowed,
  savings withdrawals, loans paid from a goal) and let the user choose to go ahead.
  Judge it day by day (negPath): on the purchase date count only allocations
  planned on or before that day, then follow every later allocation, scheduled
  saving, payback, loan payment and later-dated borrow on its own date. Warn
  only if the balance dips below zero; say on which date and when the next
  planned allocation comes.
- Open buttons (own profile): Dashboard → Transactions (right tab); section
  Overview → its tab → back to Transactions. Shared: Dashboard → section
  overview → its tab → your own profile. Category/account Opens keep their filter.

- One card format everywhere (dashboard Payments, Transactions "Payments by account",
  Expenses tab "By account", Shared Who owes who): the card TITLE is the account
  (💳 Maya Black, 🛍️ Cash, 🐷 goal, ➡️ Tito’s Maribank, 💞 Mae’s GoTyme), the
  SUBTITLE is type · due date · status ("Due Dec 15 · Pending" / "✓ Paid"). Inside
  the Items dropdown the item title is what it's for, the subtitle is date · kind.
  Never "1 item" / "3 items" in subtitles. Dashboard and Transactions use the same
  builder (payCards), so they always match; Shared uses the same groups (owList).
- Order of payment cards: solo expenses (cash/debit, cards, Borrowed paybacks) →
  solo loans → shared expenses (your own share, then send to the other person's
  accounts) → shared loans → "<other> pays you". Same in
  the Shared profile's Who owes who (shared loans after expenses). A solo loan is
  in a dropdown even when alone.
- Transactions → "🗑️ Recently deleted" (last tab, all three profiles): every deleted
  transaction (expense, Shopee PayLater plan or month, loan with its payments,
  subscription, savings deposit/withdrawal, Borrowed, income, family) is saved first in
  S.trash (trash(), kept 30 days). "Edit & restore" opens a form (name, amount, date /
  day / purchase date, category) and "♻️ Restore" puts it back with the edits (PayLater
  and loans rebuild their months; paid ticks kept). "Delete forever" asks to confirm.
- Transactions: completed expenses stay in place (no "Completed" section). Income:
  upcoming on top, received at the bottom of the section, green like paid items.
- Accounts → "✏️ Manage accounts" starts with "Income, Expenses and Savings" (Edit:
  Income/Savings names, which accounts hold expenses money), then "Your accounts".
  The Accounts list above it only shows them.
- Starting balances (Accounts, Expenses tab): "＋ Add an account" adds a new expenses
  account with its starting balance (also adds it to Expenses); ✕ removes one from
  Expenses (balance kept). Typed numbers are kept when adding/removing.
- What if (Expenses → What if, Savings → What if, Future → What if, and Shared's):
  the purchase list is saved in the doc (S.simL / S.swl / S.fwl) and stays after a
  refresh until removed; every item has Edit and ✕. Expenses → What if (solo and
  Shared, per person) starts from the Expenses Overview "Left" (calc(m).l, budget
  with carry over), so "before" always matches Expenses → Overview; purchases are
  added to that month's spending (calc(m,X)). Future → What if: Money left (allLeft) counts
  everything: starting balances (+ corrections), all income, expenses (shared,
  subscriptions, installments, Borrowed), savings allocations and family, carried
  month to month. Savings What if follows every planned goal change (fwDelta).
- Future Accumulations → Overview counts everything like Transactions → All:
  income, expenses, saved, family, plus loan payments (shown, not taken from left over).
- Future Accumulations lists every transaction too (futTx, from ledger like
  Transactions → All): one card per month ("In +₱X · Out −₱Y"), Items dropdown with
  each transaction. Overview = everything; Income/Expenses/Savings tabs = their kind.
  "Next 12 months" = from today on ("coming up"); "Year to date" = this year.
- Shared loans you pay from a goal (your settings "🐷 I pay this from savings"):
  every unpaid upcoming payment (your share) lowers that goal in Future
  Accumulations, Savings What if and negative-goal checks (fwShL in fwDelta), and
  shows in the Future lists as "Shared loan · your share · from 🐷 <goal>".
- Shared loans you pay from an expenses account (Cash etc.): your share of every
  payment in the month comes off "left over" (st().lc, shLCash) on the dashboard,
  Future Accumulations and What if (not the expenses budget). Gifts "from Gift
  savings" still to come lower the Gift goal in projections (fwDelta).
- Shared profile, share per person everywhere: a "Fhaye’s share · Mae’s share" strip
  under the month picker on every tab (headBar: Expenses, Bills, Transactions,
  Savings, Loan incl. "still to pay", Future); goal rows, "Where it went" and
  "By type" rows show "Fhaye ₱X · Mae ₱Y"; item ticks read "⏳ Fhaye ₱X".
- Shared Dashboard → Expenses rows and Shared Expenses → "By type" rows have an Items
  dropdown (shWrap, each item with date and "⏳ Fhaye ₱X") like solo's
  "By account".
- Shared savings are kept in Tonik (SHACC). Allocation lines to shared goals use the
  account "Tonik" (one-time move from GoTyme, S.tonik1, copying each pay's GoTyme
  ticks to Tonik so past shared deposits stay; seeds converted by tkLines). Texts say
  "kept in Tonik"; Accounts → Savings: "with your shared part (₱Y in Tonik)"; Shared
  Savings shows "🏦 Shared savings are kept in Tonik."
- Pay allocation per account (Transactions → Income): an account with only one line
  (one goal/purpose, e.g. Tonik → House, MariBank → Expenses) shows only "Allocated"
  (no "Transferred"). GoTyme with several goals keeps Transferred + the goals dropdown.
- Travel savings kept in BPI (e.g. for a visa's average daily balance): an allocation
  line with the account "BPI" and a goal (e.g. Travel) stays in BPI. It counts in the
  goal (bal) but never lowers the BPI balance (incBal skips only BPI lines into a goal; BPI lines to Expenses, Family, etc. still leave BPI as before) and isn't counted
  as GoTyme money (gtBal − bpiSvT). Shown as "🧳 Includes ₱X Travel savings kept in
  BPI" (Accounts → Income), "🧳 Not counted here: …" (Accounts → Savings) and
  "🧳 ₱X of this is kept in BPI" on the goal's tab (bpiSv).
- Fhaye only: extra salary (above a pay's plan) goes to GoTyme and becomes Buffer
  savings (bufX: counted in bal0, svNet, gNetR, srows; not also a GoTyme "Extra salary"
  set-aside). Default S.exDef = "GoTyme" (one-time, S.m9); options read
  "GoTyme → 🫧 Buffer savings". Books/Library savings lines are back in GoTyme (owner's
  later request; S.m10 moves MariBank → GoTyme once; seeds use GoTyme).
  In Fhaye's profile, goal lines kept in an expenses account (MariBank) are savings: not
  in that account's Expenses balance (acBal), listed as "📚 Not counted here …" in
  Accounts → Expenses. Any goal money kept outside GoTyme (BPI, MariBank) is taken out
  of the GoTyme balance (offGt) and noted on the goal's tab ("kept in MariBank").
- Fhaye only: reading goal. A savings goal "<year> End of Year Book Haul" (year FIRST,
  owner's naming; g.rd, g.yr; made once by S.rd1; old ones get a year once, S.rd3,
  renamed once, S.rd4) for end-of-year book shopping,
  kept in Tonik. One goal per year: "📅 Duplicate for <next year>" on its tab makes the
  next year's goal (same base name, same rules). Each log goes to the goal of its
  date's year (rdGoalFor: latest goal with yr ≤ that year); Payments shows one "📚 Tonik"
  card per goal; each goal's tab lists only its own logs ("Other years" lists the rest);
  offGt takes every reading goal out of GoTyme. Once a year is over AND the next year's goal exists,
  that year's goal is completed automatically (rdAuto in render, done = Dec 31 of its
  year) and moves to Savings → Completed goals; Reopen sets g.rdKeep so it stays open. Date code in fix() must not use td
  (not set yet); use new Date(). On its goal tab, "📚 Reading · <year>"
  tallies books, pages and money saved per year (no target) and has "📖 Finished it"
  (title, pages, date → S.books). Reward by page rules (S.rdR, default ≤500 ₱100, over
  500 ₱200): "⚙️ Reward rules" dropdown lists "Up to N pages → ₱X" rows plus a final
  "Over N pages" row; "＋ Add a rule", ✕ and "Save rules". Each book stores its amount
  when logged (b.amt), so rule changes never change books already logged.
  Fanfics (AO3): the log form picks "📖 Book (pages)" or "📝 Fanfic · AO3 (words)";
  words → pages at S.rdW words a page (default 300) and use the same page rules.
  A live line under the form (rdHint) shows "📝 92,000 words ≈ 307 pages → ₱100" while
  typing; the box's placeholder reads "Word count (from AO3)" for fanfics.
  Comics: "🎨 Manhwa / Manga / Manhua (chapters)" with which kind (b.ct), From chapter
  and To chapter (b.ch, b.chs); chapters → pages at S.rdC pages a chapter (default 20,
  in Reward rules). For a title already logged, From chapter fills in last + 1 (rdLast,
  same title any case; the first spelling is reused). "✅ Finished the series" (b.fin).
  The tally adds "🎨 Comic series · N chapters · ₱X". The last chosen type stays
  selected after logging (rdKL). Reading messages show above the form, then clear.
  Ongoing fanfics: type the fic's word count NOW from AO3 (b.wt); for a title already
  logged (rdLastW, any case) only the new words since the last log count (b.words =
  now − last); a lower or equal count is refused with a message. The fanfic tick is
  "🟢 Still ongoing (more chapters to come)" (owner's request): unticked = complete
  (b.fin=1), ticked = ongoing; Edit shows the same tick (re_fin inverted for fanfics). Re-reads count the full word count. The Fanfics tally counts
  each fic once (distinct titles); words and ₱ add up every part.
  Watching (same goal, same Payments card "Reading & Watching reward"): "🎬 Movie" (one
  amount, S.wtM default ₱50) and "📺 Series / Anime / K-drama (episodes)" (kind b.ct,
  From/To episode like comic chapters, next episode filled in per title, "✅ Finished
  the show"). Watching counts by TIME (owner's choice): hours = episodes × usual
  episode length of its kind (WTK: Anime 24, Donghua 20, C-drama 45, K-drama 65, Disney
  22, Cartoon 22, Series 45, Other 40 min; S.wtL) or a movie's minutes (optional, usual
  S.wtMl 120). Hour rules S.wtH (up to 2.5 hrs ₱30 · 2.5–6 ₱45 · 6–12 ₱60 · over 12
  ₱90), re-watch % S.wtRe and a watching monthly cap S.wtCap, separate from reading, all
  in ⚙️ Reward rules → 🎬 Watching (lengths editable). Logs store b.hrs (and b.mins).
  Owner's reading rules (Option A, set once by S.rd5): up to 200 ₱50 · 201–400 ₱140 ·
  401–600 ₱230 · 601–800 ₱320 · 801–1000 ₱410 · over 1000 ₱500; NO reading cap
  (owner: "no capping"). Caps are removed PERMANENTLY: no cap boxes, rdCap()/wtCap()
  always 0 (S.rd7 clears old S.rdCap/S.wtCap). The ⚙️ Reward rules sit in their OWN box
  right under the Edit goal form, in the same Edit goal section (owner's later request),
  with a "Save rules" button (eg, same as Save changes: saves the goal and the rules,
  eg → rdRead). Inside, a folded "⚙️ Reward rules" dropdown with dropdowns inside
  (owner: "too much"): 🏷️ Type names; 📚 Reading, holding its own dropdowns 📖 Rewards by
  pages read (tiers, re-read %, rdr7), 📝 Fanfic sites, 🎨 Comic kinds; 🎬 Watching, holding
  ⏱️ Rewards by hours watched (tiers, re-watch %, rdr8), 📺 Show kinds & movie length
  (holding 🎬 Movie length rdr9 — label outside the box, "min" beside it — and 📺 Minutes
  per episode rdr10), and the short-videos part titled by its type name (📱 Others). Rows in
  the rules box keep ✕ on the same line (.rdrb .add>* grid-column:auto); ka/kx reopen the
  list's dropdowns (kOpen). Add/✕ of a rule keeps its dropdowns open. Every dropdown's contents
  are indented with a faint left guide line (dd body, and the outer ⚙️ Reward rules too),
  so sub-dropdowns sit inside.
  Reading goals have no Target date / Target boxes in Edit goal (eg keeps old values). Each summary shows a short
  count/list (openA keys rdrules, rdr0–rdr6). rdr0 "🏷️ Type names": the six type labels are editable (S.rdTN[k], empty
  = usual name, emoji RDKI stays; rdKN(k) used by the log form and Edit's Type).
  The log form asks "📚 Reading / 🎬 Watching" first (rd_g; rdGrp: m/e/s = watching),
  and the Type list (rd_k, rdKOpts) only shows that group's types; changing the group
  rebuilds the list (no hidden <option>s, Safari ignores them). Add/✕ buttons and "🔄 Use these rules on
  everything already logged" stay in it.
  Also: 300 words/page, 8 pages/chapter, re-reads 50%, no reading
  cap; re-watches 25%, NO watching cap (owner removed it; S.rd6 sets S.wtCap 0). Tally adds 🎬 Movies · 📺 Shows (episodes) · 🔁
  Re-watches; the heading reads "📚 Reading & Watching · <year>".
  The list is split into sections (rdSections): 📖 Books, 📝 Fanfics, 🎨 Manhwa / Manga
  / Manhua, 🎬 Movies, 📺 Shows, each with its ₱ total. Fanfics, comics and shows group
  by title into a card ("🟢 Ongoing · up to Ep 16" / "✅ Finished", "✅ Mark finished" /
  "↩️ Still ongoing" toggles b.fin) with an Items dropdown of each log. ALWAYS newest
  first (owner): cards by their latest log (rdLG), Items newest on top, Movies/Short videos
  rows newest first, Payments reading card Items newest first. Comics and shows have two
  ticks, "✅ Finished the series/show" and "🟢 Still ongoing (new chapters/episodes coming)"
  (b.og; ticking one unticks the other, form and Edit). Card status: ✅ Finished, 🟢 Ongoing
  (latest log og), else 📖 Reading / 📺 Watching. Every log has
  Edit (rdForm/rdEdit: title, kind, pages / word count now / from–to, date, re-read,
  finished; amount worked out again, a ticked one stays ticked and moves the new amount)
  and Delete (asks to confirm; goes to Recently deleted as kind "rd").
  Edit also has Type (re_k: switch book/fanfic/comic/movie/show; the form redraws for
  it, rdEK), "Rename every log of this title" (fanfics, comics, shows). No Amount box (owner
  removed it): saving an edit works the amount out from the rules and drops any old b.ovr. ⚙️ Reward rules has "🔄 Use these rules
  on everything already logged" (rdRecalc, asks to confirm, saves the typed rules
  first; skips own amounts; ticked logs stay ticked with their original move date,
  rdPd/rdSet(b,on,dt)). Rule messages show inside the rules box (rdRN). The "New rules apply…" note sits
  under the ⚙️ Reward rules dropdown, outside its indent.
  Kinds are editable lists in ⚙️ Reward rules, each row name + number + ✕ (at least
  one stays) and "＋ Add …" (kRows/kRead/ka/kx): 📝 Fanfic sites · words per page
  (S.rdFK, default AO3 300; fanfic logs store the site in b.ct, picked in rd_fs),
  🎨 Comic kinds · pages per chapter (S.rdCK, default Manhwa/Manga/Manhua),
  📺 Show kinds · minutes per episode (S.wtKL, default the WTK list). Each log uses its
  own kind's number (rdWp/rdCp/wtLen by b.ct, any case); a removed kind still shows on
  old logs. 🎬 Movie length stays one box.
  Books can be ⏸️ Paused (reading it again later) or 🚫 Didn't finish (DNF): the book
  form's status picker (rd_st) + "Total pages" (rd_tp), REQUIRED for Paused/DNF (owner: "not
  optional"; filled from the title's last log if known; the stop page can't be past it; Edit
  needs it too). Stored b.st "p"/"d",
  b.at (page reached), b.tp; b.pages = pages read in that log. Logging the same title
  again (▶️ Continue on its card prefills the title, rdPre) asks for the page you're on
  now; only the new pages count and a page ≤ the last stop is refused. A run of logs
  (until one without st) is paid as ONE book (rdRunFix: each log gets tier(pages so
  far) − what earlier logs got), so pause + finish = the same as reading it in one go;
  DNF pays by pages read. Books with several logs or a status group into a card
  ("⏸️ Paused at p. 180 of 450" / "🚫 Didn’t finish …" / "✅ Finished · 450 pages").
  Tally: "Books finished" counts logs without st, plus "⏸️ N paused · 🚫 N DNF"
  (titles whose latest log has that status). Edit has Status / Stopped at / Total pages.
  Sections on the goal tab: "⏸️ Paused · pick up again" FIRST (titles whose latest log
  is paused, with ▶️ Continue; the current year's goal also lists books paused in
  earlier years), then 📖 Books (finished), then "🚫 Didn’t finish", then the rest
  (rdBkParts/rdBkCard). Savings → Overview goal row reads "<goal> · ⏸️ N paused"
  (rdPsTag, current reading goal only) and stays visible even at ₱0.
  ⏩ Speed ONLY for Vertical drama shows (owner's request; isVd(ct) = /vertical/i;
  rd_sp / re_sp: 1, 1.25, 1.5, 1.75, 2x; b.sp): hours = time ÷ speed (wtHrs), shown
  as "· ⏩ 2x". Hidden for movies and every other show kind. Show kind "Vertical drama" 1.5 min an
  episode (in WTK defaults; S.rd8 adds it once to a saved S.wtKL).
  📱 Short videos · TikTok (kind "s"): the owner types the day's minutes from the iPad's
  Screen Time (title box just says "Title"; empty still saves as "TikTok"; no re-watch
  tick for short videos, in the log form or Edit); hours = minutes ÷ 60, reward = watching hour
  rules × S.wtSv % (default 50, "📱 Short videos get (% of the watching reward)" in the
  rules). Own section "📱 Short videos" (plain rows) and a tally tile (hours · days · ₱).
  Rewards are an expense everywhere: category "Reading & Watching" (RDCAT, rdEnt(m)) in
  the Expenses "Where it went" pie, in Transactions (ledger rows "<icon> <title> ·
  Reading & Watching reward · <kind> · from Wants budget · into 🐷 <goal> · sent / not
  sent yet", so category Opens and Future lists include them) and in the Transactions
  "Expenses spent" tile (matches the dashboard Expenses tile).
- The click handler clears `note` at the end of every tap; only "ux" and the reading
  actions (rda|res|rdy) keep theirs, so reading messages actually show.
- Delete buttons that ask "Tap to confirm" must be listed in the click handler's ask
  regex (d…|xd|rdd|trd), or the second tap never confirms.
  "🔁 This is a re-read" gives S.rdRe % of the reward (default 50); the same title can
  be logged again for each re-read. Optional monthly cap S.rdCap (₱, empty = none):
  a log that goes over it saves only what's left, or ₱0 ("🧢 Over this month’s cap";
  kept visible with data-k0, not in Payments). All three are set in ⚙️ Reward rules.
  The tally splits 📖 Books · 📝 Fanfics · 🔁 Re-reads (count, pages/words, ₱). It
  counts in the Wants budget in the month finished (spent, stR T.w) and shows in Payments
  as "📚 Tonik · Reading reward" (rdCard, group tick + mini ticks, carried if unpaid).
  Its due date is the LAST day of the month of the earliest unpaid log (rdDue), e.g.
  "Due Jan 31 · Pending".
  Ticking moves it from the expenses account (shAcc) into the goal (mv + sv with rd);
  not counted as Saved in Left over (no double count), not GoTyme money (offGt).
- Shared goals: starting balance per person (Add goal and Edit goal: Fhaye’s /
  Mae’s), saved as one o:1 entry by "each" with sp [F,M] (setStartSh). Old ones
  without an owner count half each.
- Solo Savings "In savings" tile subtitle: "In savings · ₱X incl. shared" (own savings +
  your part of shared goals, shGoals().mine). Accounts → Savings row: "GoTyme · ₱X with
  your shared part (₱Y)". Only when there are shared goals.
- A goal's "+₱X this month/period" is gNetR(range, goal) everywhere (Dashboard →
  Savings, Savings → Overview goal rows, the goal's own tab): exactly what moves
  bal() in that range (ticked allocations per account, deposits/withdrawals without
  starting balances, Borrowed/lent, paid gifts, shared loans from the goal, ticked
  loan payments except "already paid until" and card-paid ones). Balances are bal().
- Solo Savings → Overview "💞 Shared savings" rows: "You +₱X · Shared +₱Y this month"
  (your own deposits this month, no starting balances · the goal's change this month).
  Never the all-time "Your part".
- Shared profile goal rows (Savings → Overview and Dashboard → Savings): "Fhaye +₱X ·
  Mae +₱Y this month/this period" (each person's deposits in the period, no starting
  balances), never all-time parts. Shared Dashboard → Expenses rows: subtitle is only
  "Fhaye ₱X · Mae ₱Y" (item names live in the Items dropdown).
- Shared Dashboard → Expenses rows and Shared Expenses → "By type" rows (shWrap) turn
  green ("✓ All paid") once every item in them is ticked by everyone who owes;
  paid items inside the Items dropdown are green/struck too.
- Solo Bills "💞 Shared on Shopee PayLater" only lists items where you have a share;
  hidden when you pay nothing (those show in "<other> pays you").
- Solo Loan → "💞 Shared loans · your pending share" keeps the month's payments after
  they're ticked (green "✓ Paid", like solo loans in "Due in <month>").
- No "Send payments to… (not set)" option. Accounts have no "built-in" tag.
- A credit card marked "subscriptions" (Maya Black) is charged in the month of the
  subscription (no statement shift), so it shows in that month everywhere.
- Ticked card bills and Borrowed paybacks come out of the expenses account (shAcc)
  in Accounts, so Accounts balances follow the Expenses tab.
- Zero-share shared items never count as pending items of yours.
- Installment plan cards (Expenses → Bills) use the same format: plan name, then
  "💳 Shopee PayLater · Dec 2026 – Feb 2027 · Next due Dec 15 · Pending". No counts.
- Credit card bought in full, paid from savings (e.g. future BPI CC): record it as a
  Loan with "Pay in full (one payment)" (or installments), paid from a goal, and
  "Send payments to" = the card ("💳 BPI CC (your card)" lists the user's own
  credit cards except Shopee PayLater and the subscription card). Payments then
  fall on that card's due date after its billing day, and the card shows as
  "💳 BPI CC · Loan · card bill paid from savings". Never in the expenses budget.
- Completed loans (every payment ticked; in Shared, both people's ticks) leave the
  active lists and counts and move to Loan → "✅ Completed" (tab shown only when
  there is one), like Savings → Completed goals: green all-paid card, "Completed
  <date> · ➡️ send-to · Monthly Jun – Nov 2026", Items with each payment. The Shared
  dashboard Loans list adds a "✅ Completed loans" row. Unticking moves it back.
  Loan rows say "Paid in full" / "Monthly <first> – <last>", never "6 installments".
- Completed Borrowed (every payback ticked) also goes to Loan → "✅ Completed"
  (own "🐷 Borrowed" heading when loans are there too) and leaves Expenses → Bills,
  which gets a "✅ Completed borrowed" row instead. Borrowed cards read
  "Borrowed · Dec 2026 – Nov 2027 · Next due Dec 15 · Pending", dropdown "Items".
- A shared purchase you paid for both with cash/debit: your share shows inside the
  "🛍️ <account> · Paid when bought" card of the account the money left (the one
  Accounts deducts it from, shAcc), as "Shared · you paid for both · your share ·
  💞 <other> pays you ₱X". The other person's share stays in "<other> pays you".
  There is no "You paid (shared)" group. Display only: balances are unchanged.
- Payment alerts when one of you pays the other (ticks a share owed to the other):
  - In-app: "🔔 New: <other> paid you ₱X" box at the top of the payer's partner's
    dashboard, from the other's ticks (seen keys in S.seenP; "✓ Got it" clears).
  - Phone: ntfy.sh. Settings in Shared → Dashboard "🔔 Phone notifications"
    (S.ntfy = {t: secret channel, h: hide names/amounts}, in the shared doc).
    Ticking sends to "<t>-fhaye" / "<t>-mae" (the receiver's); settle up too.
- Nudges: each "<other> pays you" card with something unpaid has "🔔 Nudge" (shows
  "Nudged · again" once used today). It saves {to, dest, keys} in the sender's
  S.nudges and buzzes the other's ntfy channel. The other sees "🔔 Reminders" at
  the top of their dashboard until they tap OK or tick those items.
- New shared items: adding a shared expense, subscription, installment or loan in
  Shared logs it in the shared doc (S.addLog, adder = money-who) and buzzes the
  other's ntfy channel. The other sees "🔔 New shared from <adder>" on their
  dashboard ("your share ₱X", or "you paid · <adder> owes you ₱X") until "✓ Got it".

- Reading goal tab texts stay short (owner: "too much"): no rules paragraph, only "💡 Comes
  from your Wants budget and goes to Tonik when you tick it in Payments. Rules: Edit goal →
  ⚙️ Reward rules." No "What you finish in <year> goes here" line. "📅 Duplicate for <next
  year>" is a row AFTER "Done saving for this?" (Complete goal), shown until next year's goal
  exists. Tally tiles flow (rdsum, auto-fill 150px; tiles at 0 are hidden; Saved is a full
  row). The log form (rdf) is 2 columns on phones and 3 on iPad (≥700px), rows by CSS
  order: Reading/Watching + Type (+ kind/status) → Title (full width) → the number boxes
  (pages/words/from–to/minutes) BESIDE the date → hint, ticks, button. It is a wrapping
  flex row (owner: "maximize the spaces"): boxes in a row share the full width, no empty
  cells (2 per row on phones, up to 3 on iPad). Placeholders short
  ("Minutes today", "Minutes (usual 120)").
  Default type names (RDKD, owner's): 📖 Novel · 📝 Fanfic · 🎨 Comics · 🎬 Movie · 📺 Series
  · 📱 Others (short videos).
- Trial site: trial.html is made from index.html by `python3 make-trial.py` (no Firebase,
  every storage key prefixed "trial:", yellow "🧪 Trial site" banner). Run it after every
  change and commit both.

- Reading goal, owner's later requests:
  - Novels: the "📖 Books" section, "Books finished" tile, card/row tag and "Novels paused
    last year" all say Novel(s) (rdTag "Novel"; short videos tag "Others").
  - Novel series: "📚 Part of a series" tick (rd_sr) shows "Series name" (rd_sn) and
    "Volume / book #" (rd_sv), stored b.ser / b.vol, shown as "📚 Stormlight #2" (rdSer). The
    next volume fills in from the series' last one (rdSerLast, any case) unless typed. Edit
    has Series / Volume.
  - Fanfic box placeholder is just "Word count now" (no site name); hints don't name AO3.
  - Fanfic pause / DNF (owner gives total words + current chapter): the status picker
    (rd_st) shows for fanfics too; Paused/DNF asks "Total word count" (rd_p), "Chapter
    you’re on" (rd_fc) and "Chapters posted" (rd_tp, filled from the last log). Words read =
    round(total × chapter ÷ chapters) (rdPos; b.st, b.at = chapter, b.tp = chapters, b.wt =
    total). Only words past the last position count (rdLastW uses rdPos). Runs are paid as
    one read like books (rdRunFix/rdOpen/rdBkL/rdLastTp take a kind, "f"). Paused fics go to
    "⏸️ Paused · pick up again" with ▶️ Continue (rdcn "f|title"); DNF fics stay in Fanfics
    as "🚫 Didn’t finish at ch 5 of 20 · 15,000 words read". Edit has Status / Chapter /
    Chapters posted. rdPaused counts paused novels and fics.

  - The log button always reads "<icon> Log" (📖 Log, 🎬 Log, 📱 Log, ⏸️ Log, 🚫 Log),
    never "Finished it" / "Watched it" / "Pause it".
  - Physical books for comics and fanfics: "📕 Physical book (counts by pages, like a
    novel)" tick (rd_ph / re_ph, b.phys). Ticked, the log follows the NOVEL rules (pages,
    ✅/⏸️/🚫 status with required total pages, runs paid as one, ▶️ Continue keeps the tick
    via rdPrePh) but stays in its own section (kind stays c/f). Cards read "📕 450 pages".
    Paused physical comics/fanfics also go to "⏸️ Paused · pick up again" (PZ keys
    "<kind>|title"). Edit's tick redraws the form (rdEPh).

## Checking changes
Load the page headless (Playwright, Firebase blocked) and click through every tab
in all three profiles; there must be no console errors.
- Logo: the browser tab icon (favicon) is the original R logo, made bolder. The pink
  rounded-tile R is ONLY the phone home-screen icon (apple-touch-icon). The faded
  watermark in the middle of the background and the password screen use the original R. No logo in the header.
