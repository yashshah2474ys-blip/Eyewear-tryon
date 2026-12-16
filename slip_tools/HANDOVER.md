# Slip work handover (read first in a new chat)

1. Read `slip_tools/RULEBOOK.txt` (same as Drive file "CLAUDE RULEBOOK v3").
   Also read `slip_tools/GOODS_STATUS.md` (new-goods shipment: what is done and what is still open).
2. Main sheet: Google Drive id `1MtG5CjqWFzG_Ho7WI1CSNh1NsY4Gd301JUj9ai8Utws` (EZRA STREET - MAIN GODOWN STOCK).
   Download as xlsx, use `slip_tools/find_cell.py` (`Book(xlsx).find(tab, power, add, block)`) to get cell + stock.
3. Batch file = CSV in Drive titled `CLAUDE SLIP <dd-mm> batchN`, columns:
   `slip_id,status,party,tab,cell,power,add,qty,note,slip` (status READY; slip = existing slip no. to add to, else blank = new slip).
   Owner loads with 📦 Stock → 📥 → A (loader v19f, `slip_tools/ClaudeInbox_f.gs`).
4. ONE batch file at a time. Verify every load in `_HISTORY` before making the next. Big loads (>80 lines) time out: split.
5. Every slip reply: match staff total, list given lines, end with "Staff missed: ..." (check stock for every not-given line).
6. Stock can only go DOWN through the loader (auto-adjusts up if given > stock). Put-backs/moves need a small Apps Script.
7. Report format: table "paper line -> entered as (tab, axis block, cell) -> prs". Always write the AXIS for cyl/comp lines.
   Don't flag short stock (loader auto-adjusts). Ask only real doubts; check a lens exists before asking.
8. Same-day slip parties (put slip = their slip no. today): RIAZ, SUNNY, MUNNA, ASGAR, YUSUF, MOIDUL. Ignore sub-party names on their papers.
   Every other paper = new slip. A new paper for a party is a NEW slip, never a correction of an old one unless the owner says so.
9. Timeout: if the loader says "Exceeded maximum execution time", download the sheet, see which lines posted, trash the file,
   upload only the remaining lines (slip = the slip number already opened).

## State at end of 26-11 (chat 1)
- Last posted: batch66 -> slips 510 (Yusuf) and 517 (Sudershan Malda). All of 26-11 verified up to slip 517.
- Today's same-day slips: SUNNY 490, MUNNA 500, RIAZ 504, MOIDUL 505, YUSUF 510.
- Nothing pending. Next job: RAJ RANCHI, 13 pages mixed items -> read 3-4 pages at a time, hold, match packing slip,
  then upload in parts of ~60 lines (part 1 = new slip, later parts slip = that number). Next batch number: batch67.

## STATE 14 Dec 2026 (update every time work changes; owner asked for this)
- Tools: stock sheet is read/changed via the Google Drive tools + Apps Script one-offs in the owner's Drive. Do NOT use Zapier (owner objected). Every file/script goes to Drive, tell the name, delete after owner verifies.
- Pending, waiting on owner:
  1. Photo of the PG BRC HMC -6/-4 sheet (new goods) - not received yet (14 Dec).
  2. SCRIPT fixMarcoPgBrcHmc (Drive Doc 1wryrpLo8li_ty0AncWg1NaNNA6qjQIp5xvNDZrRTh-I): fixes MARCO PG BRC HMC tab - frozen header row 4 only showed cyl 0-2.00 (grid now goes to -4.00 in B:R and W:AM) and the "use OUT / IN" warning fired for cyl -2.25..-4.00 (protection exceptions only covered B:J / W:AE). Owner is running it; then CHECK the tab and DELETE the script from Drive.
  3. BRC green prog lot (item 6, 17,812 prs = 10,801 + 7,011): not added. 30 prs Plano ADD 1.00 + 30 prs Plano ADD 1.25 already given from the 7,011 lot -> deduct when added. Need: EZRA or 56 NO, and were the 60 prs already sold on slips.
  4. Print sheet done: Eco Cyl KT HC 180/90 blank + stock (Drive PDF "PRINT Eco Cyl KT HC 180-90 only..."), delete when owner says printed.
- Factory rates seen: plus comp BRC prog HMC green 7.5 RMB (+0.6 for 3+1 range), plus comp prog HC 6.5 (+0.6). Landed cost needs owner's RMB rate and freight/duty.
- Intact: owner will update November, then upload new ledger file for a check + redo of the sales analysis.

## STATE 16 Dec 2026
- Done/closed: fixMarcoPgBrcHmc ran (script deleted), -6/-4 new goods sent by owner, slip 922 UPPAR STOCK closed at 499. Blank-sheet PDFs v3 + Connect BRC Blue 1.56 minus stock/blank PDF are in Drive (delete when owner says printed). makeBossViewTabs script + "SPLIT TEST COPY" file sit in Drive, parked (compound tab split: owner will say).
- ALI FARWAH big slip, page by page (owner's choice). Page 1 (Plano+Cyl grid, 491.5 prs, all column totals matched staff) split into 3 batch files: partA (Connect BRC SV HMC + Dark PG SV HC, 64 lines, slip new, slip_id ALI1) UPLOADED to Drive "CLAUDE SLIP 16-12 ali farwah page1 partA", waiting for owner to load. Then partB (Marco BRC Blue HMC 19 + Marco PG BRC HMC 32 lines, slip = number opened by partA), then partC (Marco PG BRC Blue HMC 32 lines). Verify each in _HISTORY before the next. Pages 2-4 + 2-4 later pages go onto the same slip.
- Column map on this paper: BRC=Connect BRC SV HMC (ch=Choice=Connect), B-BLUE with "Marco" written = Marco BRC Blue HMC, PG = Dark PG SV HC, BRC PG = Marco PG BRC HMC, B-BLUE PG = Marco PG BRC Blue HMC, HC = Bird SV HC (not given).
- Owner loads partA himself, no check needed by Claude; waits for "loaded" + next picture. In partB: put Marco BRC Blue HMC -3.25 / cyl 0.00 (stock shows 2) as a SEPARATE slip, party STOCK DIFFERENCE, qty 2; -5.25 B-Blue = 2.5 prs given (already in partB). Page 1 B-BLUE x lines still staff-missed: -1.75 (stock 19.5), -4.75 (stock 6).

## Update 16-12 (Ali Farwah + Raj Optical)
- Ali Farwah slip 958: pages 1-4 + missed items + stock differences all loaded. DONE.
- Raj Optical slip 978: all 12 order pages loaded (pages1-2, 3-4, 5-6, 7-8, 9-10, 11-12) + Connect KT 2-pair correction (F12 now 5 pairs).
- Raj rules: red tick + "Paul" = other godown, NOT deducted, counts only toward staff page total and packing slip. Staff names (Dipak, Dip, Deepak, Jam) ignored. Staff page totals match when Paul lines are included.
- Packing slip 384.5 = 308 deducted (+2 Connect KT) + Paul/other godown. Open: packing slip shows (-) PG BRC KT Marco 14.5, posted 11.5 (3 short); owner said -1.25 Add +1.75 (E16) NOT given. Unresolved difference, ask staff.
- Fixes this day: PG KT HC (hardcode, no BC) = DARK PG KT HC (-), not MARCO PG BRC KT. Wrong Marco F10 posting reversed with script fixMarcoF10 v2 (put-back lines in _HISTORY).
- Loader time-out: check _HISTORY for the slip, trash posted files, new file for the remainder only.
- Apps Script run from the editor: avoid Yes/No dialogs (they time out); use toast.
- Drive: PRINT PDFs still to delete when owner says printed.

## Update 16-12 (evening): Ali Farwah slip 958 pages 5-6 + Raj/President
- Raj slip 978 final corrections loaded (Connect KT F12 +2, PG KT F16 +3). President slip 982 loaded (49 lines, 28.5 pairs).
- Ali Farwah slip 958 extra pages (plano/HC KT/BRC KT/cyl/SV grids) loaded in parts A-G + F + minus-KT 1.5 pair. Slip 958 total = 2136.5 = packing slip.
- Rules learned: BRC column cell marks matter per cell: "c14" = C.14, "OR" = Orbit, plain "c" = Connect. Never apply a mark to the whole column.
- Packing slip: Choice goes to Connect; Connect/Marco/C.14 blue prog stock is one pool (brand mismatch on packing slip is fine).
- Wrong-tab correction recipe: script puts stock back (IN rows), second script takes wrong rows off the slip and cancels fake auto-adjust STOCK DIFFERENCE lines. Scripts used toast only.
- Pending: stock-difference file for staff-missed (Bird SV HC, cyl KT, Connect KT HC cells) waiting for owner to load; Dark PG SV HC and Marco BRC Blue staff-missed NOT posted (owner awaiting staff reply).
- Drive cleanup pending (owner to say): PRINT PDFs, SCRIPT fixMarcoF10 v2, fixC14, fixC14b2 docs.
