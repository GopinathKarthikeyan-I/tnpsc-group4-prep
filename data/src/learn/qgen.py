"""Helpers for the Aptitude Guide: bilingual text + verified question builder."""
import random
from fractions import Fraction as Fr

def B(en, ta): return {'en': en, 'ta': ta}

def inr(x):
    """Indian digit grouping; keeps up to 2 decimals."""
    x = Fr(x)
    neg = x < 0; x = abs(x)
    if x.denominator == 1: s, dec = str(x.numerator), ''
    else:
        v = round(float(x), 2); s, dec = f'{v:.2f}'.split('.'); dec = '.' + dec.rstrip('0')
        if dec == '.': dec = ''
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
        if head: parts.insert(0, head)
        s = ','.join(parts + [tail])
    return ('-' if neg else '') + s + dec

def fmt(x):
    """Whole numbers with Indian commas; terminating decimals as decimals; others as mixed fractions (13 1/3)."""
    x = Fr(x)
    if x.denominator == 1: return inr(x)
    d = x.denominator
    while d % 2 == 0: d //= 2
    while d % 5 == 0: d //= 5
    if d == 1 and x.denominator <= 1000: return f'{float(x):g}' if abs(x) < 1e6 else inr(x)
    w, r = divmod(abs(x.numerator), x.denominator)
    sign = '-' if x < 0 else ''
    return f'{sign}{w} {r}/{x.denominator}' if w else f'{sign}{r}/{x.denominator}'

class Q:
    def __init__(self, tp, seed): self.tp, self.rows, self.rng = tp, [], random.Random(seed)
    def add(self, unit, q, qt, right, wrong, x, xt, e='', et='', ot=None, lvl=1):
        opts = [right] + list(wrong)
        assert len(opts) == 4 and len(set(map(str, opts))) == 4, (q, opts)
        order = list(range(4)); self.rng.shuffle(order)
        o = [str(opts[i]) for i in order]
        d = dict(id=f'AG-{self.tp}-{len(self.rows)+1}', src='Aptitude Guide', part='B', unit=unit, tp=self.tp,
                 q=q, qt=qt, o=o, a='ABCD'[order.index(0)], x=x, xt=xt, lvl=lvl)
        if ot: d['ot'] = [str(ot[i]) for i in order]
        if e: d['e'], d['et'] = e, et
        self.rows.append(d); return d
