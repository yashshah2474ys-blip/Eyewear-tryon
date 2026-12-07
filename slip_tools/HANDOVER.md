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

## State at 03-12 (checked 03-12 ~13:00)
- Repo RULEBOOK.txt synced to Drive "CLAUDE RULEBOOK - slip reading v4" (adds Raj Optical rules).
- _HISTORY last posted: slip 624 MOIDUL, 03-12 12:49 (21 lines, 173 prs). Before it: 623 M.M CANING ST 12:44.
- Today's slips so far (03-12): SUNNY 601, RIYAAZ 604, MOIDUL 613 + 624, MUNNA 615 (YUSUF / ASGAR none yet).
- No CLAUDE SLIP batch CSV pending in Drive (last Claude batch file = "28-11 uppar part09", trashed).
- Next slip no. will be 625.
- 03-12 batch1 uploaded (Drive 13j52HZhEZqQIfMgImg6_S9xIBstpc-uB, 65 lines): ANIL CHENNAI 195 / Kohinoor 119 / VARDHAMAN BHUSAWAL 100.
  Expect slips ~625-627. Verify in _HISTORY, then trash the file.
- Owner: lines crossed by party/boss are NOT given (not staff-missed). Ask doubts one by one.
- VERIFIED 03-12 13:20: 625 ANIL CHENNAI 31/195, 626 KOHINOOR 22/119, 627 VARDHAMAN BHUSAWAL 12/100. batch1 trashed.
  On hold: Anil compound prog HC (Marco Comp Prog HC (+) x180 +1.50/+1.75 +0.50 A+2.50) - owner to ask boss.
  Next batch: 03-12 batch2.
- 03-12 batch2 (Vardhaman+M.M) was uploaded with WRONG party (Bhusawal) and trashed before loading. Party = VARDHAMAN CANNING STREET.
  Ready in scratchpad, not uploaded: Anas blue (53 lines, 150) then Anas gold (56 lines, 151, slip = Anas no).
  Tapan Saha: open doubts (cyl BRC KT read 80 vs staff 76.5; PG BRC minus read 17 vs staff 20.5).
- Reading: "A+2.00 TO 1/2 A+3.00" = every add in range, qty each; staff dot/tick each add written in blue. "e"/circled e = C = Connect.
- 03-12 batch3 uploaded (1spWg0KY9bGnWcG_xOGWSvT2MQ7Ug8Rxy): VARDHAMAN CANNING STREET 36 lines/395, M.M CANING ST 19 lines/12.5. Next: Anas blue, then Anas gold.
- VERIFIED 13:44: 628 VARDHAMAN CANNING STREET 36/395, 629 M.M CANING ST 19/12.5. batch3 trashed.
- batch4 anas part1 uploaded (1E0G17oGu_X9JMxFn5D3fuK2fiAN7Yr8s): A.ONE OPTICAL /ANAS, Marco LR BRC Blue Prog (+) 53 lines/150.
  Then part2 = gold 56 lines/151 with slip = Anas slip no. Then Tapan Saha 2 parts (scratchpad tapan_p1/p2.csv).
- VERIFIED 13:56: 630 A.ONE OPTICAL /ANAS part1 (blue 53/150). batch5 anas part2 (gold 56/151, slip 630) uploaded. Then Tapan p1 (new) + p2. Tapan PG BRC -5.00 = 1.5 (owner).
- VERIFIED 14:02: 630 Anas part2 (gold 56/151) -> Anas total 301. batch6 tapan part1 (60 lines/98.5, new slip) uploaded; part2 67 lines/117.5 -> slip = Tapan no.
- VERIFIED 14:08: 631 TAPAN SAHA part1 60/98.5. batch7 tapan part2 (67/117.5, slip 631) uploaded.
- VERIFIED 14:15: 631 TAPAN SAHA part2 67/117.5 -> Tapan total 216. batch7 trashed. Nothing pending in Drive.
  Today's slips by Claude: 625 ANIL CHENNAI, 626 KOHINOOR, 627 VARDHAMAN BHUSAWAL, 628 VARDHAMAN CANNING STREET,
  629 M.M CANING ST, 630 A.ONE OPTICAL /ANAS (301), 631 TAPAN SAHA (216). Next batch: 03-12 batch8.
  Open: Anil 625 compound prog HC (Marco Comp Prog HC (+) x180 +1.50/+1.75 +0.50 A+2.50) - owner asking boss.
- batch8 mahasin did not load -> trashed; re-uploaded same 46 lines as batch9 mahasin (1Q0qal0sScGaNXSPSp79VgNx3sEPd6hA7).
- ON HOLD (only when owner says staff gave): add to Mahasin slip -> Marco Poly PG BRC Blue Prog +0.75 A+1.75 1; Marco Cyl PG BRC KT -0.50 x90 A+1.25 1/2;
  Marco Cyl PG BRC KT +0.25 x180 A+2.25 2 (owner asked staff to give).
  NEXT after batch8 verify: STOCK DIFFERENCE (OUT): Marco PG BRC KT HMC (-) -2.00 A+1.50 1, -2.00 A+2.75 1/2 (not physically there).
- VERIFIED 14:54: 632 MAHASIN STOCK 46/36.5 (batch9; big loads take a few minutes - don't call it failed early). batch9 trashed.
- batch10 stock difference uploaded: STOCK DIFFERENCE, Marco PG BRC KT HMC (-) -2.00 A+1.50 1 (D22), A+2.75 0.5 (I22).
  Still ON HOLD: Mahasin 3 add-on lines (owner will say when staff gave).
- VERIFIED 15:01: 633 STOCK DIFFERENCE (2 lines, 1.5 prs). batch10 trashed. Nothing pending in Drive. Next batch: 03-12 batch11.

## 03-12 batch11 UPLOADED 15:34 (Drive id 15j-qvFbRpxc19yAszdLln6DX5GvrJA-r) - 72 lines, 296.5 prs
- GUPTA SILIGURI 1, KANAIYA AHMEDABAD 15 (paper said "Kanmaya" = Kanaiya), KOHINOOR 119, VINOD BHAI 6, HARVAL 10, SOLO 49, YUSUF 59.5 (new), RIYAAZ 28 -> slip 604, SUNNY 9 -> slip 601.
- Kohinoor -3.25/-3.75/-4.25 x = NOT supposed to be given (owner). Staff missed: none.
- Owner: envelope letter D on slip is staff's envelope mark. Sunny last line +1.50 A+2.50 = KT HC (Connect), 2 prs.
- Still ON HOLD: Mahasin 3 add-ons, Anil 625 comp prog HC.
- batch11 hit max execution time. VERIFIED posted: 634 GUPTA SILIGURI 1, 635 KANAIYA AHMEDABAD 15, 636 KOHINOOR 119, 637 VINOD BHAI 6, 638 HARVAL 10, 639 YUSUF 59.5, 604 RIYAAZ +28. Sunny + Solo NOT posted (cells untouched). batch11 trashed.
- batch12 uploaded (id 1iN3r2ksoJECkDlvnm6IniNzwY-4gelWu): SUNNY 9 -> 601, SOLO 49 new. 20 lines. Lesson: ~70 lines can time out; keep batches <= ~50 lines.
- VERIFIED batch12: SUNNY +9 on 601, 640 SOLO 49, STOCK DIFFERENCE IN 1 (Solo +1.25 A+2.25). batch12 trashed.
- 638 posted as HARVAL but is HARUN -> owner to rename in sheet.
- batch13 uploaded (id 1C2ZyJvStFL59pAOF-ckPnsvEi_0mgUI0): 32 lines 123 prs. JEET 9, SUNNY +11 (601), RIYAAZ +5 (604), GUPTA SILIGURI 8, SUDARSHAN 58, KANAIYA AHMEDABAD 32.
- Owner suspects earlier mistakes. Slips 600-624 C.14 BRC SV lines may have used the cancelled "plain BC = C.14" rule: 601 Sunny, 606 Arup, 620 Hamza, 613/624 Moidul -> recheck only if owner resends papers.
- VERIFIED batch13: 641 JEET 9, 642 GUPTA SILIGURI 8, 643 SUDARSHAN 58, 644 KANAIYA AHMEDABAD 32, SUNNY +11 (601), RIYAAZ +5 (604), STOCK DIFFERENCE IN 2.5. batch13 trashed. Nothing pending in Drive.
- Owner: keep 638 as HARVAL (do not rename).

## 05-12 Counter Stock 577 check
- Owner's staff totals for slip 577: Connect BRC SV HMC 103, Orbit BRC SV HMC 30.5. Sheet: Connect 101.5, Orbit 30.5 (match).
- Connect short 1.5: owner says -3.50 -0.75 (E36) staff gave 3, sheet had 2 -> +1 pair.
- batch14 uploaded (Drive id 1sTyvzf_7fLAdB7cSEdpFSjGBhlYgzpXS): COUNTER STOCK slip 577, Connect BRC SV HMC E36 -3.50 -0.75, +1. Remaining 0.5 gap in Connect still unexplained.
- CORRECTION: owner says staff Connect total = 101.5 = sheet. Slip 577 matches (Connect 101.5, Orbit 30.5). batch14 trashed unloaded. No change needed. Do not upload fixes before the owner confirms a mismatch.
- Owner: D12 half pair in Connect was cancelled by him by mistake. Asked to add both lines. batch14 uploaded again: COUNTER STOCK slip 577, Connect BRC SV HMC E36 -3.50 -0.75 +1, D12 -0.50 -0.50 +0.5 (total Connect -> 103). Verify after owner loads.
- batch14 FAILED to open slip 577 (old slip, loader only adds to recent slips). Trashed. Owner enters the 2 lines (E36 -3.50 -0.75 +1, D12 -0.50 -0.50 +0.5) manually. Nothing pending in Drive. Lesson: loader can't add to old slips; tell owner up front.

## 07-12 Bengal Chasmawala (new slip) - batch15 uploaded (Drive id: see Drive title "CLAUDE SLIP 07-12 batch15")
- 41 lines, 739 prs = packing slip. Connect BRC KT HMC 343 (plano +1.00..+2.50 = 250 with +2.25 given 10, + 93 plus-sph lines), Marco BRC KT HMC (+) 10 (+0.50 A+1.75, owner confirmed), Connect BRC SV (-) 303 + (+) 40, Orbit (-) -4.25 x10, -6.00 x3 (owner confirmed) + (+2.00) 15, C.14 BRC SV (+0.25) 15.
- Owner wants PARTY-WISE confirmation (one party at a time). Waiting on owner for: Guddu Bhai (minus 45 vs card 40), Moidul (item unclear), Manoj Hajipur (ready), C-STOCK card (party? messy), Gupta Siliguri (BRC Blue prog c doubt).
- Keep staff-missed Bengal KT (+) not-given list (owner has not said which are not supposed).
- VERIFIED batch15: slip 688 BENGAL CHASMAWALA 739 (all lines). batch15 trashed.
- batch16 uploaded (title "CLAUDE SLIP 07-12 batch16 ..."): 42 lines. MANOJ HAJIPUR 250, GUDDU BHAI 56, MOIDUL 1 (C.14 BRC Double Coating -2.00 -2.50), GUPTA SILIGURI 22, YUSUF 15.5 (card; "C-STOCK" note ignored, N marks ignored). All new slips (no Moidul/Yusuf slip yet on 07-12). Expect 1 stock difference: Eco Cyl KT HC ×135 -1.00 A+2.50 (0 stock).
- Owner prefers: party-wise confirmation, ONE file with several parties, less uploads. Not-given lines: Yusuf card ½ -0.50 -0.25 had x (C.14 BRC SV stock 4) - owner has not said.

## 07-12 (second wave) status
- batch16 + batch17 VERIFIED (slips 689 Manoj Hajipur, 690 Guddu Bhai, 691 Moidul, 692/694 Gupta Siliguri, 693 Yusuf, 695 stock difference). Loader keeps ONE line per (party, cell) per file: never two lines with the same party+tab+cell in one file, merge qty (Yusuf ECO CYL KT HC x90 -1.25 lost 6 pairs this way).
- batch18 (Moidul +54 on 691, Yusuf x6 fix on 693, Sudarshan 14, Riaz 5) was loaded by the owner; NOT verified by me (owner said no more help). Drive files for batch16-18 trashed.
- Gupta auto stock-difference IN earlier: 667 MARCO CYL PG PROG HC x90 -0.75 A+1.25, 666 C.14 BRC SV HMC -0.75 -0.75.
- On hold: Mahasin 632 add-ons, Anil 625.
