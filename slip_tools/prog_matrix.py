"""BRC green prog lots: print matrix after pairs given.  Usage: python3 -I prog_matrix.py goods.xlsx out.xlsx
goods.xlsx = export of 'yash goods'; grids are in tab 'ff order' (HIGHER 10,801 rows 157-169, LESS 7,011 rows 176-188).
GIVEN holds every pair already given (sph, add) -> pairs. Update it whenever the owner gives more; keep GOODS_STATUS.md in step."""
import sys, openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.worksheet.properties import PageSetupProperties
from openpyxl.utils import get_column_letter as L
ADDS = [1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0]
GIVEN_HIGHER = {(0.5, 1.25): 1, (0.5, 1.5): 7}
GIVEN_LESS = {(0.0, 1.0): 93, (0.0, 1.25): 163, (0.0, 1.5): 99, (0.0, 1.75): 23, (0.0, 2.0): 20, (0.0, 2.5): 30}
_jit = {0.0: [10,20,20,20,20,20,20,0,0], .25: [3,0,0,0,0,5,5,5,2], .5: [3,0,0,0,0,5,0,0,0], .75: [3,5,0,5,5,5,0,0,0],
        1.0: [1,3,0,0,0,5,5,0,0], 1.25: [0,0,5,5,5,5,0,0,0], 1.5: [0,0,2,5,5,5,0,0,0], 1.75: [0,0,2,2,5,5,0,3,0], 2.0: [0,0,2,2,0,5,5,0,0]}
for s, row in _jit.items():
    for a, q in zip(ADDS, row):
        if q: GIVEN_LESS[(s, a)] = GIVEN_LESS.get((s, a), 0) + q
for k in [(0.5, 1.0), (0.5, 1.25), (0.75, 2.0), (1.0, 1.25), (1.25, 1.5), (1.25, 1.75), (1.25, 2.0), (1.5, 1.75), (1.5, 2.0), (1.75, 1.5), (1.75, 2.25)]:  # 28 Dec slip BRC PROG, 11 ticked lines x 2 prs
    GIVEN_LESS[k] = GIVEN_LESS.get(k, 0) + 2
_saha = {(0.0, 1.5): 20, (0.0, 1.75): 10, (0.25, 1.25): 6, (0.5, 2.25): 10, (0.75, 1.0): 3, (0.75, 1.25): 3, (0.75, 1.75): 10, (0.75, 2.0): 5,
         (0.75, 2.25): 5, (1.0, 2.25): 10, (1.0, 2.5): 6, (1.25, 1.5): 2, (1.25, 1.75): 4, (1.25, 2.0): 7, (1.75, 1.5): 4, (1.75, 1.75): 4,
         (1.5, 1.5): 3, (1.5, 1.75): 2, (2.0, 2.25): 3, (2.0, 2.5): 5}   # 29 Dec slip, 122 prs (staff column totals 46+44+19+13)
for k, q in _saha.items():
    GIVEN_LESS[k] = GIVEN_LESS.get(k, 0) + q
for k, q in {(0.25, 1.25): 5, (0.5, 1.25): 5, (2.0, 2.0): 2}.items():   # staff-missed pairs, owner said deduct
    GIVEN_LESS[k] = GIVEN_LESS.get(k, 0) + q
for k, q in {(0.0, 1.0): 2, (0.0, 1.25): 2, (0.0, 1.5): 5, (0.0, 1.75): 3, (0.0, 2.0): 5, (0.0, 2.25): 3, (0.0, 2.5): 3, (2.0, 2.0): 2, (1.5, 2.0): 2}.items():   # 30 Dec, owner: lower set
    GIVEN_LESS[k] = GIVEN_LESS.get(k, 0) + q
for k, q in {(0.0, 1.75): 1, (0.0, 1.0): 10, (0.0, 1.5): 30, (0.0, 2.0): 30}.items():   # 31 Dec, owner: lower set
    GIVEN_LESS[k] = GIVEN_LESS.get(k, 0) + q
for k, q in {(0.0, 1.5): 10, (0.75, 1.25): 10, (0.75, 1.75): 10, (0.75, 2.0): 10}.items():   # 01 Jan kohinoor, lower set
    GIVEN_LESS[k] = GIVEN_LESS.get(k, 0) + q
for k, q in {(0.0, 1.0): 20, (0.0, 1.25): 20, (0.0, 1.5): 4, (0.0, 2.5): 5, (0.25, 1.25): 5, (0.5, 1.25): 9, (0.5, 2.25): 2, (0.75, 1.25): 5, (1.0, 1.25): 2, (1.25, 1.75): 10, (1.25, 2.0): 5, (1.5, 1.75): 10, (1.75, 1.75): 2, (1.75, 2.0): 3, (2.0, 1.75): 1, (2.25, 2.25): 1}.items():   # 01 Jan staff stock list 104 prs, lower set
    GIVEN_LESS[k] = GIVEN_LESS.get(k, 0) + q
GIVEN_LESS[(1.5, 2.25)] = GIVEN_LESS.get((1.5, 2.25), 0) + 1   # 01 Jan, owner: lower set
GIVEN_LESS[(0.5, 1.5)] = GIVEN_LESS.get((0.5, 1.5), 0) + 1   # 02 Jan, owner: lower set (Connect BRC prog)
thin = Side(style='thin'); B = Border(left=thin, right=thin, top=thin, bottom=thin)
lgt = PatternFill('solid', fgColor='F2F2F2'); yel = PatternFill('solid', fgColor='FFF2A8')
def build(wb, src, name, title, r0, r1, ded):
    ws = wb.create_sheet(name); rows = []
    for r in range(r0, r1 + 1):
        a = src.cell(r, 1).value; a = a if a < 10 else a / 100
        rows.append((a, [src.cell(r, c).value if isinstance(src.cell(r, c).value, (int, float)) else None for c in range(2, 11)]))
    before = sum(v for _, vs in rows for v in vs if v); given = sum(ded.values())
    ws.cell(1, 1, title).font = Font(bold=True, size=13); ws.merge_cells('A1:K1')
    ws.cell(4, 1, 'SPH \\ ADD')
    for j, a in enumerate(ADDS + ['TOTAL']): ws.cell(4, 2 + j, ('+%.2f' % a) if j < 9 else a)
    for c in range(1, 12):
        x = ws.cell(4, c); x.font = Font(bold=True, size=10); x.fill = lgt; x.border = B; x.alignment = Alignment(horizontal='center')
    colt = [0] * 9
    for i, (a, vs) in enumerate(rows):
        r = 5 + i; ws.cell(r, 1, ('+%.2f' % a) if a else '0.00 (PLANO)').font = Font(bold=True, size=10); ws.cell(r, 1).fill = lgt
        ws.row_dimensions[r].height = 22; tot = 0
        for j, v in enumerate(vs):
            d = ded.get((a, ADDS[j]), 0); c = ws.cell(r, 2 + j)
            if v is not None:
                nv = v - d; c.value = nv; tot += nv; colt[j] += nv
                if d: c.fill = yel; c.font = Font(bold=True, size=10)
        ws.cell(r, 11, tot).font = Font(bold=True)
        for c in range(1, 12):
            x = ws.cell(r, c); x.border = B; x.alignment = Alignment(horizontal='center', vertical='center')
    r = 5 + len(rows); ws.cell(r, 1, 'TOTAL').font = Font(bold=True)
    for j, t in enumerate(colt): ws.cell(r, 2 + j, t).font = Font(bold=True)
    ws.cell(r, 11, sum(colt)).font = Font(bold=True)
    for c in range(1, 12):
        x = ws.cell(r, c); x.border = B; x.fill = lgt; x.alignment = Alignment(horizontal='center')
    ws.cell(r + 2, 1, 'Before: %d prs   Given (yellow cells): %g prs   Now: %d prs' % (before, given, sum(colt))).font = Font(bold=True, size=11)
    ws.merge_cells(start_row=r + 2, start_column=1, end_row=r + 2, end_column=11)
    ws.column_dimensions['A'].width = 14
    for c in range(2, 12): ws.column_dimensions[L(c)].width = 9.5
    ws.page_setup.orientation = 'landscape'; ws.page_setup.paperSize = 9; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1
    ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    return before, given, sum(colt)
# 02 Jan, lower set (owner): BRC prog, 9 prs
for k, q in {(1.5, 1.5): 3, (0.0, 1.0): 3, (0.0, 1.25): 3}.items():
    GIVEN_LESS[k] = GIVEN_LESS.get(k, 0) + q
if __name__ == '__main__':
    src = openpyxl.load_workbook(sys.argv[1], data_only=True)['ff order']
    wb = openpyxl.Workbook(); wb.remove(wb.active)
    print(build(wb, src, 'HIGHER 10801', 'BRC GREEN PROG (1.56) - HIGHER SET (10,801 prs) - after pairs given', 157, 169, GIVEN_HIGHER))
    print(build(wb, src, 'LESS 7011', 'BRC GREEN PROG (1.56) - LESS SET (7,011 prs) - after pairs given', 176, 188, GIVEN_LESS))
    wb.save(sys.argv[2])
