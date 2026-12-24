"""Gate-level figures for patterns/ (unit grid: s.P(ux, uy) -> mm, 1 unit = 2.54 mm).

Each function draws one figure on a gen_sch.Sch. SPECS gives the intended behaviour of each
figure; scripts/verify_logic.py simulates KiCAD's netlist of the generated file against it.
When adding a figure, append its function, its FIGS entry and its SPECS entry at the end of each list.
"""
from figures_bjt import Pen

U = 2.54
TIMER = "patterns/14_system_controllers_timing/timer_555.kicad_sch"
SRAM = "patterns/12_memory_storage/sram_matrix.kicad_sch"


def timer_555(s):
    p = Pen(s); w = p.w
    p.pwr("VCC", 9, 4); p.rv("R1", "5k", 9, 8); w((9, 4), (9, 6.5)); w((9, 9.5), (9, 13)); w((9, 13), (9, 15.5)); p.rv("R2", "5k", 9, 17)
    w((9, 18.5), (9, 21)); w((9, 21), (9, 23.5)); p.rv("R3", "5k", 9, 25); w((9, 26.5), (9, 28)); p.pwr("GND", 9, 28)
    u1, u2 = s.g("CMP", "U1", 20, 12), s.g("CMP", "U2", 20, 22)
    p.lab("CONT", 6, 13); w((6, 13), (9, 13)); w((9, 13), (17, 13)); p.lab("REF", 6, 21); w((6, 21), (9, 21)); w((9, 21), (17, 21))
    s.tin(u1["P"], "THRES"); s.tin(u2["N"], "TRIG")
    g1, g2 = s.g("OR2", "G1", 32, 13), s.g("AND2", "G2", 32, 23)
    w((23, 12), (29, 12)); w((23, 22), (29, 22)); s.tin(g1["B"], "RST"); s.tin(g2["B"], "RESET")
    s.g("NOR2", "G3", 42, 14); s.g("NOR2", "G4", 42, 22)
    w((35, 13), (39, 13)); w((35, 23), (39, 23))
    w((45, 14), (46, 14), (46, 17), (37, 17), (37, 21), (39, 21))
    w((45, 22), (46, 22)); w((46, 22), (46, 19), (36, 19), (36, 15), (39, 15)); w((46, 22), (50, 22))
    inv = s.g("NOT", "U4", 56, 22); w((50, 22), tuple(round(v / U, 3) for v in inv["I"])); s.tout(inv["O"], "OUT")
    w((50, 22), (50, 14), (53, 14)); p.q("Q1", 55, 14); w((56, 12), (56, 10), (59, 10)); p.lab("DISCH", 59, 10, "right"); w((56, 16), (56, 17)); p.pwr("GND", 56, 17)
    r = s.g("NOT", "U3", 20, 31); s.tin(r["I"], "RESET"); s.tout(r["O"], "RST")
    p.text("555 timer core. U1, U2, R1-R3, Q1 and U4 follow the block diagram.\\n"
           "G1-G4 and U3 are our own expansion of its FLIP-FLOP box, chosen\\n"
           "to match the function table. With CONT left open, CONT is about\\n"
           "2/3 VCC and REF about 1/3 VCC.", 6, 38)


def check_555(sim):
    """Levels are in units of VCC/6: CONT = 4, REF = 2."""
    sim.apply({"GND": 0, "CONT": 4, "REF": 2, "THRES": 0, "TRIG": 6, "RESET": 0})
    n = 0
    def step(reset, trig, thres, high):
        nonlocal n
        sim.apply({"RESET": reset, "TRIG": trig, "THRES": thres})
        got = sim.get("OUT"), sim.get("DISCH")
        assert got == ((1, None) if high else (0, 0)), (reset, trig, thres, got)
        n += 1
    # reset wins over everything; the state afterwards is low
    for trig in (0, 1, 3, 6):
        for thres in (0, 3, 5, 6): step(0, trig, thres, False)
    step(1, 3, 3, False)                       # hold low
    step(1, 1, 3, True); step(1, 3, 3, True)   # trigger, hold high
    step(1, 3, 5, False); step(1, 3, 3, False) # threshold, hold low
    step(1, 1, 5, True); step(1, 3, 5, False)  # both: trigger wins
    # astable: THRES and TRIG tied to the capacitor, which ramps between 1/3 and 2/3
    for v, high in ((0, True), (1, True), (3, True), (5, False), (3, False), (1, True), (3, True), (5, False)): step(1, v, v, high)
    # an external CONT voltage moves both thresholds
    sim.apply({"CONT": 2, "REF": 1}); step(1, 0, 0, True); step(1, 3, 3, False); step(1, 1.5, 1.5, False)
    return n


def sram_matrix(s):
    p = Pen(s); w = p.w
    def g2(kind, ref, x, y, a, b, out):
        g = s.g(kind, ref, x, y); s.tin(g["A"], a); s.tin(g["B"], b); s.tout(g["Y"], out)
    for ref, y, i, o in (("U1", 11, "A1", "ROW0"), ("U2", 16, "ROW0", "ROW1"), ("U3", 23, "A0", "COL0"), ("U4", 28, "COL0", "COL1")):
        g = s.g("NOT", ref, 11, y); s.tin(g["I"], i); s.tout(g["O"], o)
    bus = []
    for c in (0, 1):
        x = 30 + 28 * c
        for r in (0, 1):
            y = 13 + 12 * r; k = 2 * r + c
            a = s.g("AND2", "G%d" % (k + 6), x, y); s.tin(a["A"], "ROW%d" % r); s.tin(a["B"], "WC%d" % c)
            l = s.g("DLATCH", "L%d%d" % (r, c), x + 9, y - 1); w((x + 3, y), (x + 6, y)); s.tin(l["D"], "IO", 1)
            t = s.g("TRI", "T%d%d" % (r, c), x + 16, y - 2); w((x + 12, y - 2), (x + 14, y - 2)); w((x + 18, y - 2), (x + 20, y - 2))
            w((x + 16, y - 4), (x + 16, y - 5)); p.lab("ROW%d" % r, x + 16, y - 5, "right")
        w((x + 20, 7), (x + 20, 11)); w((x + 20, 11), (x + 20, 23)); w((x + 20, 23), (x + 20, 33), (x + 22, 33)); p.lab("BL%d" % c, x + 20, 7, "right")
        s.g("TRI", "S%d" % c, x + 24, 33); w((x + 24, 31), (x + 24, 30)); p.lab("COL%d" % c, x + 24, 30, "right"); w((x + 26, 33), (x + 26, 37))
        bus.append(x + 26)
    w((bus[0], 37), (bus[1], 37)); w((bus[1], 37), (88, 37)); o = s.g("TRI", "S2", 90, 37); w((90, 35), (90, 34)); p.lab("OEN", 90, 34, "right"); s.tout(o["O"], "IO")
    g2("NOR2", "G1", 11, 46, "CS_N", "WE_N", "WR")
    g2("NOR2", "G2", 29, 46, "CS_N", "OE_N", "RD"); g2("AND2", "G3", 45, 46, "RD", "WE_N", "OEN")
    g2("AND2", "G4", 62, 46, "WR", "COL0", "WC0"); g2("AND2", "G5", 79, 46, "WR", "COL1", "WC1")
    p.text("Static RAM reduced to 2 rows x 2 columns x 1 bit.\\n"
           "L00-L11 stand for the storage cells.\\n"
           "The write data (IO) goes straight to the cells, not over the\\n"
           "bit lines BL0 and BL1, so that the figure can be simulated.", 6, 56)


def check_sram(sim):
    n = 0
    def cyc(cs, we, oe, addr, data=None):
        nonlocal n
        sim.apply({"CS_N": 1, "WE_N": 1, "OE_N": 1, "IO": None})        # address changes only while idle
        sim.apply({"A0": addr & 1, "A1": addr >> 1})
        sim.apply({"IO": data}); sim.apply({"CS_N": cs, "WE_N": we, "OE_N": oe})
        out = sim.get("IO")
        if we == 0: sim.apply({"WE_N": 1, "CS_N": 1})
        n += 1
        return out
    for word in range(16):
        for a in range(4): cyc(0, 0, 1 if word & 1 else 0, a, word >> a & 1)     # write with OE high or low
        for a in range(4): assert cyc(0, 1, 0, a) == word >> a & 1, (word, a)
        for a in range(4):
            assert cyc(1, 1, 0, a) is None and cyc(0, 1, 1, a) is None, "output not released"
            cyc(1, 0, 1, a, 1 - (word >> a & 1))                                 # not selected: must not write
        for a in range(4): assert cyc(0, 1, 0, a) == word >> a & 1, ("disturbed", word, a)
    return n


FIGS = [(TIMER, 66 * U, 44 * U, "555 timer core", timer_555),
        (SRAM, 97 * U, 62 * U, "Static RAM matrix (2 x 2 x 1 bit)", sram_matrix)]
SPECS = {TIMER: check_555, SRAM: check_sram}
