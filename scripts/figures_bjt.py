"""Transistor-level figures for families/ (bipolar DIP ICs; unit grid: s.P(ux, uy) -> mm, 1 unit = 2.54 mm).

Each function draws one figure on a gen_sch.Sch. NETS gives the intended connectivity as groups
of "ref.pin" that must share a net; scripts/verify_logic.py compares it with KiCAD's netlist.
Sources for the circuits are listed in the README of each family directory. The figures are redrawn,
not traced: values are written only where the source prints them. Reference designators follow the
source where it prints them (LM393) and are our own otherwise.
When adding a figure, append its function, its FIGS entry and its NETS entry at the end of each list.
"""
U = 2.54


class Pen:
    """Unit-grid helpers on top of gen_sch.Sch."""
    def __init__(self, s):
        self.s, self.n = s, 0
        s.autoj = True

    def w(self, *pts): self.s.wire(*(self.s.P(*p) for p in pts))

    def lab(self, name, x, y, side="left"): self.s.label(name, *self.s.P(x, y), side=side)

    def _put(self, lib, ref, val, x, y, ref_at, val_at, **kw):
        P = self.s.P
        self.s.sym(lib, ref, val, *P(x, y), ref_at=P(*ref_at), val_at=P(*val_at), **kw)

    def q(self, ref, x, y, kind="NPN", flip=False, dy=0):
        """NPN: collector up, PNP: emitter up. The base is on the left, or on the right with flip."""
        kw = {"mirror": "y"} if kind != "PNP" and flip else {"rot": 180} if kind == "PNP" and flip else {"mirror": "x"} if kind == "PNP" else {}
        at = (x - 3.2, y - 1) if flip else (x + 1.5, y + dy)
        self._put("structures:Q_" + kind, ref, "", x, y, at, at, **kw)

    def rv(self, ref, val, x, y): self._put("Device:R", ref, val, x, y, (x + .75, y - .5), (x + .75, y + .5))

    def rh(self, ref, val, x, y): self._put("Device:R", ref, val, x, y, (x - 1.2, y - 1.7), (x - 1.2, y - .9), rot=90)

    def cv(self, ref, x, y): self._put("Device:C", ref, "", x, y, (x + 1, y - .7), (x + 1, y + .7))

    def d(self, ref, x, y, k):
        """Diode with its cathode towards k = up / down / left / right."""
        at = (x - .5, y - 1) if k in ("left", "right") else (x + .8, y)
        self._put("Device:D", ref, "", x, y, at, at, rot={"left": 0, "up": 270, "right": 180, "down": 90}[k])

    def isrc(self, ref, val, x, y): self._put("structures:ISRC", ref, val, x, y, (x + 1.3, y - .5), (x + 1.3, y + .5))

    def pwr(self, kind, x, y):
        self.n += 1
        self.s.sym("power:" + kind, "#PWR%02d" % self.n, kind, *self.s.P(x, y))

    def text(self, t, x, y): self.s.text(t, *self.s.P(x, y))


# ------------------------------------------------------------------ darlington_array
def uln2003a(s):
    p = Pen(s); w = p.w
    p.lab("IN", 7, 14); w((7, 14), (12, 14)); w((12, 14), (17, 14)); p.rh("R1", "2.7k", 18.5, 14)
    w((20, 14), (24, 14)); w((24, 14), (28, 14)); p.q("Q1", 30, 14)
    w((24, 14), (24, 22), (26, 22)); p.rh("R2", "7.2k", 27.5, 22); w((29, 22), (31, 22)); w((31, 22), (33, 22))
    p.rh("R3", "3k", 34.5, 22); w((36, 22), (38, 22))
    w((31, 16), (31, 18)); w((31, 18), (31, 22)); w((31, 18), (35, 18)); p.q("Q2", 37, 18)
    w((38, 20), (38, 22)); w((38, 22), (38, 25))
    w((31, 12), (31, 8), (38, 8)); w((38, 16), (38, 8)); w((38, 8), (42, 8)); w((42, 8), (46, 8)); w((46, 8), (52, 8))
    p.lab("OUT", 52, 8, "right")
    w((42, 8), (42, 4), (45.5, 4)); p.d("D2", 47, 4, "right"); w((48.5, 4), (52, 4)); p.lab("COM", 52, 4, "right")
    p.d("D1", 12, 20, "up"); w((12, 14), (12, 18.5)); w((12, 21.5), (12, 25), (38, 25))
    p.d("D3", 46, 16, "up"); w((46, 8), (46, 14.5)); w((46, 17.5), (46, 25), (38, 25)); p.pwr("GND", 38, 25)
    p.text("ULN2003A, one of seven channels. COM and GND are shared.\\n"
           "D3 is a parasitic path of the chip, not a diode to be used.\\n"
           "ULN2004A: R1 = 10.5k. ULN2002A: a 7 V Zener and 10.5k.", 7, 32)


# ------------------------------------------------------------------ bipolar_comparator
def lm393(s):
    p = Pen(s); w = p.w
    tops = (("Q9", 15), ("Q10", 29), ("Q11", 43), ("Q12", 63), ("Q14", 73))
    p.lab("BIAS", 8, 10); prev = 8
    for i, (ref, x) in enumerate(tops):
        p.q(ref, x, 10, "PNP", dy=-1); w((prev, 10), (x - 2, 10)); prev = x - 2
        w((x + 1, 8), (x + 1, 4))
        if i: w((tops[i - 1][1] + 1, 4), (x + 1, 4))
    p.pwr("VCC", 30, 4)
    # inputs: emitter followers Q1 / Q4 with D2 / D3 and the by-pass diodes D1 / D4
    w((16, 12), (16, 13.5)); p.d("D2", 16, 15, "down"); w((16, 16.5), (16, 19)); w((16, 19), (16, 21)); p.q("Q1", 15, 23, "PNP")
    w((16, 25), (16, 26)); p.pwr("GND", 16, 26)
    p.lab("IN-", 5, 23); w((5, 23), (9, 23)); w((9, 23), (13, 23)); w((9, 23), (9, 19), (11, 19)); p.d("D1", 12.5, 19, "right")
    w((14, 19), (16, 19)); w((16, 19), (20, 19)); w((9, 23), (9, 26.5)); p.d("D5", 9, 28, "up"); w((9, 29.5), (9, 31)); p.pwr("GND", 9, 31)
    w((44, 12), (44, 13.5)); p.d("D3", 44, 15, "down"); w((44, 16.5), (44, 19)); w((44, 19), (44, 21)); p.q("Q4", 45, 23, "PNP", True)
    w((44, 25), (44, 26)); p.pwr("GND", 44, 26)
    p.lab("IN+", 55, 23, "right"); w((55, 23), (51, 23)); w((51, 23), (47, 23)); w((51, 23), (51, 19), (49, 19)); p.d("D4", 47.5, 19, "left")
    w((46, 19), (44, 19)); w((44, 19), (40, 19)); w((51, 23), (51, 26.5)); p.d("D6", 51, 28, "up"); w((51, 29.5), (51, 31)); p.pwr("GND", 51, 31)
    # differential pair and mirror
    p.q("Q2", 22, 19, "PNP"); p.q("Q3", 38, 19, "PNP", True)
    w((30, 12), (30, 15)); w((23, 17), (23, 15), (30, 15)); w((37, 17), (37, 15), (30, 15))
    w((23, 21), (23, 34)); w((23, 34), (23, 36)); w((23, 34), (29, 34), (29, 38)); p.q("Q5", 24, 38, flip=True); p.q("Q6", 36, 38)
    w((26, 38), (29, 38)); w((29, 38), (34, 38)); w((37, 21), (37, 34)); w((37, 34), (37, 36))
    for x in (23, 37): w((x, 40), (x, 41)); p.pwr("GND", x, 41)
    # gain stages and open-collector output
    w((37, 34), (61, 34)); p.q("Q7", 63, 34); w((64, 36), (64, 37)); p.pwr("GND", 64, 37)
    w((64, 12), (64, 28)); w((64, 28), (64, 32)); w((64, 28), (71, 28)); p.q("Q13", 73, 28); w((74, 30), (74, 31)); p.pwr("GND", 74, 31)
    w((74, 12), (74, 22)); w((74, 22), (74, 26)); w((74, 22), (81, 22)); p.q("Q8", 83, 22); w((84, 24), (84, 25)); p.pwr("GND", 84, 25)
    w((84, 20), (84, 17), (87, 17)); p.lab("OUT", 87, 17, "right")
    p.text("LM393 / LM2903, one of two comparators.\\n"
           "Q and D1-D4 numbers are those of the source.\\n"
           "The source does not draw the shared circuit that makes BIAS.\\n"
           "The input clamp (Q15 of the source) is left out.", 5, 49)


# ------------------------------------------------------------------ bipolar_opamp
def lm358b(s):
    p = Pen(s); w = p.w
    for a, b in zip((24, 51, 58, 66, 77), (51, 58, 66, 77, 83)): w((a, 4), (b, 4))
    p.pwr("VCC", 24, 4)
    p.isrc("I1", "6u", 24, 8); w((24, 4), (24, 6)); w((24, 10), (24, 14))
    p.lab("IN-", 6, 22); w((6, 22), (10, 22)); p.q("Q1", 12, 22, "PNP"); w((13, 24), (13, 25)); p.pwr("GND", 13, 25)
    w((13, 20), (13, 18), (16, 18)); p.q("Q2", 18, 18, "PNP"); w((19, 16), (19, 14), (24, 14)); w((29, 16), (29, 14), (24, 14))
    p.q("Q3", 30, 18, "PNP", True); w((35, 20), (35, 18), (32, 18)); p.q("Q4", 36, 22, "PNP", True); w((35, 24), (35, 25)); p.pwr("GND", 35, 25)
    p.lab("IN+", 6, 29); w((6, 29), (40, 29), (40, 22), (38, 22))
    w((19, 20), (19, 33)); w((19, 33), (19, 35)); w((19, 33), (24, 33), (24, 37)); p.q("Q5", 20, 37, flip=True); p.q("Q6", 28, 37)
    w((22, 37), (24, 37)); w((24, 37), (26, 37)); w((29, 20), (29, 32)); w((29, 32), (29, 35))
    for x in (19, 29): w((x, 39), (x, 40)); p.pwr("GND", x, 40)
    w((29, 32), (44, 32)); w((44, 32), (48, 32)); p.q("Q7", 50, 32, "PNP"); w((51, 34), (51, 35)); p.pwr("GND", 51, 35)
    p.cv("C1", 44, 27); w((44, 28.5), (44, 32)); w((44, 25.5), (44, 21), (66, 21))
    p.isrc("I2", "6u", 51, 8); w((51, 4), (51, 6)); w((51, 10), (51, 26)); w((51, 26), (51, 30)); w((51, 26), (55, 26)); p.q("Q8", 57, 26)
    w((58, 24), (58, 4)); w((58, 28), (58, 30), (63, 30)); p.q("Q9", 65, 30); w((66, 32), (66, 35)); p.pwr("GND", 66, 35)
    p.isrc("I3", "100u", 66, 8); w((66, 4), (66, 6))
    ys = (10, 14, 17, 21, 25, 28)
    for a, b in zip(ys, ys[1:]): w((66, a), (66, b))
    w((66, 14), (74, 14)); p.q("Q10", 76, 14); w((77, 12), (77, 4)); w((77, 16), (77, 18), (80, 18)); p.q("Q11", 82, 18); w((83, 16), (83, 4))
    w((83, 20), (83, 21)); w((83, 21), (83, 22.5)); p.rv("R1", "", 83, 24); w((83, 25.5), (83, 28))
    w((66, 17), (74, 17), (74, 19)); p.q("Q12", 75, 21, flip=True); w((77, 21), (83, 21)); w((74, 23), (74, 28), (78, 28)); w((78, 28), (83, 28))
    p.isrc("I4", "120u", 78, 32); w((78, 28), (78, 30)); w((78, 34), (78, 35)); p.pwr("GND", 78, 35)
    w((66, 25), (70, 25), (70, 40), (80, 40)); p.q("Q13", 82, 40, "PNP"); w((83, 28), (83, 38)); w((83, 42), (83, 43)); p.pwr("GND", 83, 43)
    w((83, 28), (89, 28)); p.lab("OUT", 89, 28, "right")
    p.text("LM358B / LM2904B, one of two amplifiers.\\n"
           "I1-I4 are boxes in the source; the currents are approximate"
           "\\n(6u means 6 uA).\\n"
           "GND is the V- pin (VCC- in a split supply).", 6, 48)


# ------------------------------------------------------------------ rs232_bipolar
def mc1488(s):
    p = Pen(s); w = p.w
    p.lab("V+", 7, 4)
    for a, b in zip((7, 16, 33, 40), (16, 33, 40, 54)): w((a, 4), (b, 4))
    p.lab("V-", 7, 50)
    for a, b in zip((7, 16, 24, 38, 49), (16, 24, 38, 49, 59)): w((a, 50), (b, 50))
    p.rv("R1", "8.2k", 16, 8); w((16, 4), (16, 6.5)); w((16, 9.5), (16, 12)); w((16, 12), (16, 15)); w((16, 15), (16, 16.5))
    for ref, name, y in (("D1", "A", 12), ("D2", "B", 15)):
        p.lab(name, 7, y); w((7, y), (10, y)); p.d(ref, 11.5, y, "left"); w((13, y), (16, y))
    p.d("D3", 16, 18, "down"); w((16, 19.5), (16, 20.5)); p.d("D4", 16, 22, "down"); w((16, 23.5), (16, 26)); w((16, 26), (16, 29))
    p.rv("R2", "3.6k", 10, 28.5); w((16, 26), (10, 26), (10, 27)); w((10, 30), (10, 31)); w((10, 31), (13, 31)); p.q("Q1", 15, 31, "PNP")
    w((10, 31), (10, 33)); p.pwr("GND", 10, 33)
    w((16, 33), (16, 36)); w((16, 36), (16, 41.5)); p.rv("R3", "10k", 16, 43); w((16, 44.5), (16, 50))
    w((16, 36), (24, 36)); w((24, 36), (30, 36)); w((24, 36), (24, 41)); p.q("Q2", 25, 43, flip=True); w((24, 45), (24, 50))
    p.q("Q3", 32, 36); w((33, 34), (33, 29)); w((33, 29), (33, 14)); w((33, 14), (33, 9.5)); p.rv("R4", "6.2k", 33, 8); w((33, 6.5), (33, 4))
    w((33, 14), (37, 14)); p.q("Q4", 39, 14); w((40, 12), (40, 4)); w((40, 16), (40, 17.5)); p.rv("R6", "70", 40, 19); w((40, 20.5), (40, 23))
    w((33, 29), (35, 29)); p.d("D5", 36.5, 29, "right"); w((38, 29), (40, 29)); w((40, 29), (49, 29))
    p.d("D6", 40, 26, "up"); w((40, 23), (40, 24.5)); w((40, 27.5), (40, 29)); p.d("D7", 49, 26, "down"); w((49, 23), (49, 24.5)); w((49, 27.5), (49, 29))
    w((49, 29), (49, 36)); w((33, 38), (38, 38)); w((38, 38), (46, 38)); p.q("Q5", 48, 38)
    w((38, 38), (38, 45)); p.rv("R5", "3.7k", 38, 46.5); w((38, 48), (38, 50))
    w((49, 40), (49, 43)); w((49, 43), (49, 45)); w((27, 43), (49, 43)); p.rv("R7", "70", 49, 46.5); w((49, 48), (49, 50))
    for a, b in zip((40, 49, 54, 59), (49, 54, 59, 63)): w((a, 23), (b, 23))
    p.d("D8", 54, 12, "up"); w((54, 4), (54, 10.5)); w((54, 13.5), (54, 23)); p.d("D9", 59, 38, "up"); w((59, 23), (59, 36.5)); w((59, 39.5), (59, 50))
    p.rh("R8", "300", 64.5, 23); w((66, 23), (69, 23)); p.lab("OUT", 69, 23, "right")
    p.text("MC1488 / SN75188, one driver. Driver 1 has input A only (no D2).\\n"
           "V+ and V- are the two supplies; the logic side is referred to GND.\\n"
           "Resistor values are nominal, as printed in the source.", 7, 57)


def mc1489(s):
    p = Pen(s); w = p.w
    w((23, 4), (28, 4)); w((28, 4), (41, 4)); p.pwr("VCC", 28, 4)
    p.lab("RC", 7, 16); w((7, 16), (14, 16)); w((14, 16), (17, 16)); p.rh("R1", "8.4k", 18.5, 16); w((20, 16), (28, 16)); w((28, 16), (31, 16)); w((31, 16), (38, 16))
    p.lab("A", 5, 26); w((5, 26), (7, 26)); p.rh("R2", "4k", 8.5, 26)
    for a, b in zip((10, 12, 14, 16), (12, 14, 16, 20)): w((a, 26), (b, 26))
    w((14, 16), (14, 26)); p.d("D1", 12, 30, "up"); w((12, 26), (12, 28.5)); w((12, 31.5), (12, 34)); p.rv("R3", "10k", 16, 30); w((16, 26), (16, 28.5)); w((16, 31.5), (16, 34))
    p.q("Q1", 22, 26, "NPN_Schottky"); p.rv("R4", "9k", 23, 8); w((23, 4), (23, 6.5)); w((23, 9.5), (23, 20)); w((23, 20), (23, 24)); w((23, 20), (28, 20))
    p.q("Q2", 30, 20, "NPN_Schottky"); p.rv("R5", "5k", 28, 8); w((28, 4), (28, 6.5)); w((28, 9.5), (28, 16)); w((31, 18), (31, 16))
    p.q("Q3", 40, 16, "NPN_Schottky"); p.rv("R6", "1.66k", 41, 8); w((41, 4), (41, 6.5)); w((41, 9.5), (41, 12)); w((41, 12), (41, 14)); w((41, 12), (46, 12)); p.lab("Y", 46, 12, "right")
    for x, y in ((23, 28), (31, 22), (41, 18)): w((x, y), (x, 34))
    for a, b in zip((12, 16, 23, 31), (16, 23, 31, 41)): w((a, 34), (b, 34))
    p.pwr("GND", 31, 34)
    p.text("MC1489 / SN75189, one receiver. RC = Response Control pin.\\n"
           "R1 is 1.84k in the MC1489A / SN75189A.\\n"
           "Resistor values are nominal, as printed in the source.", 5, 41)


F = "families/"
FIGS = [
    (F + "darlington_array/uln2003a.kicad_sch", 59 * U, 38 * U, "Darlington driver (ULN2003A, one channel)", uln2003a),
    (F + "bipolar_comparator/lm393.kicad_sch", 93 * U, 55 * U, "Bipolar comparator (LM393, one channel)", lm393),
    (F + "bipolar_opamp/lm358b.kicad_sch", 95 * U, 54 * U, "Single-supply operational amplifier (LM358B, one channel)", lm358b),
    (F + "rs232_bipolar/mc1488.kicad_sch", 76 * U, 63 * U, "RS-232 line driver (MC1488, one driver)", mc1488),
    (F + "rs232_bipolar/mc1489.kicad_sch", 53 * U, 47 * U, "RS-232 line receiver (MC1489, one receiver)", mc1489),
]

# written from the source drawings, not from the code above
NETS = {
    F + "darlington_array/uln2003a.kicad_sch": [
        "R1.1 D1.K", "R1.2 Q1.B R2.1", "Q1.E Q2.B R2.2 R3.1", "Q2.E R3.2 D1.A D3.A", "Q1.C Q2.C D2.A D3.K", "D2.K"],
    F + "bipolar_comparator/lm393.kicad_sch": [
        "Q9.B Q10.B Q11.B Q12.B Q14.B", "Q9.E Q10.E Q11.E Q12.E Q14.E", "Q9.C D2.A", "D2.K D1.K Q1.E Q2.B",
        "D1.A Q1.B D5.K", "Q10.C Q2.E Q3.E", "Q11.C D3.A", "D3.K D4.K Q4.E Q3.B", "D4.A Q4.B D6.K",
        "Q2.C Q5.C Q5.B Q6.B", "Q3.C Q6.C Q7.B", "Q12.C Q7.C Q13.B", "Q14.C Q13.C Q8.B", "Q8.C",
        "Q1.C Q4.C D5.A D6.A Q5.E Q6.E Q7.E Q13.E Q8.E"],
    F + "bipolar_opamp/lm358b.kicad_sch": [
        "I1.1 I2.1 I3.1 Q8.C Q10.C Q11.C", "I1.2 Q2.E Q3.E", "Q1.B", "Q4.B", "Q1.E Q2.B", "Q4.E Q3.B",
        "Q2.C Q5.C Q5.B Q6.B", "Q3.C Q6.C C1.2 Q7.B", "I2.2 Q7.E Q8.B", "Q8.E Q9.B",
        "I3.2 Q9.C C1.1 Q10.B Q12.C Q13.B", "Q10.E Q11.B", "Q11.E R1.1 Q12.B", "R1.2 Q12.E I4.1 Q13.E",
        "Q1.C Q4.C Q5.E Q6.E Q7.C Q9.E I4.2 Q13.C"],
    F + "rs232_bipolar/mc1488.kicad_sch": [
        "D1.K", "D2.K", "R1.1 R4.1 Q4.C D8.K", "R1.2 D1.A D2.A D3.A", "D3.K D4.A", "D4.K R2.1 Q1.E", "R2.2 Q1.B",
        "Q1.C R3.1 Q2.C Q3.B", "Q3.C R4.2 Q4.B D5.A", "Q3.E R5.1 Q5.B", "Q5.E R7.1 Q2.B", "Q4.E R6.1",
        "R6.2 D6.K D7.A D8.A D9.K R8.1", "D5.K D6.A D7.K Q5.C", "R8.2", "R3.2 Q2.E R5.2 R7.2 D9.A"],
    F + "rs232_bipolar/mc1489.kicad_sch": [
        "R2.1", "R2.2 D1.K R3.1 Q1.B R1.1", "R1.2 R5.2 Q2.C Q3.B", "R4.2 Q1.C Q2.B", "R6.2 Q3.C", "R4.1 R5.1 R6.1",
        "D1.A R3.2 Q1.E Q2.E Q3.E"],
}
