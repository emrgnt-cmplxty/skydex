"""Counts every number of the note again from readings.csv. Plain Python 3, no network: python3 recount.py"""
import csv, os, re
from datetime import datetime
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = list(csv.DictReader(open(os.path.join(HERE, 'readings.csv'), encoding='utf-8')))
PLACES, PRACTICE, FIRST = 'published places', 'star list, 21 practice plates', 'star list, first lot'
BEFORE = (PLACES, PRACTICE, FIRST)          # read before we knew the page


def pieces(r):
    "middles of the pieces of a broken exposure, in minutes after the log's middle"
    if not r['their_open_UT']:
        return []
    log = datetime.strptime(r['their_log_middle_UT'], '%Y-%m-%dT%H:%M')
    log = log.hour * 60 + log.minute
    spans = re.findall(r'(\d\d):(\d\d)-(\d\d):(\d\d)', r['their_open_UT'])
    return [((int(a) * 60 + int(b) + int(c) * 60 + int(d)) / 2 - log + 720) % 1440 - 720 for a, b, c, d in spans]


def theirs(r): return float(r['their_middle_minus_log_min'])
def ours(r): return float(r['our_minutes_after_log'])
def count(r): return int(r['asteroids_that_agree'])
def away(minutes, r): return min(abs(minutes - x) for x in [theirs(r)] + pieces(r))
def fits(r): return away(ours(r), r) <= 6
def decided(r): return r['their_verdict'] not in ('unclear', 'not in the table') and r['their_middle_minus_log_min'] != ''


def enough(r, least):
    "at least so many asteroids agree, and fewer on every track moved sideways"
    return count(r) >= least and int(r['moved_tracks_most'] or 0) < count(r)


PLATES = {}
for r in ROWS:
    PLATES.setdefault(r['plate_label'], []).append(r)

# 1. every plate on which three asteroids agree, read before we knew the page
both, unclear = [], []
for name, L in PLATES.items():
    good = [r for source in BEFORE for r in L if r['our_source'] == source and r['passes_our_rule'] == 'yes']
    if good and decided(good[0]):
        both.append(good[0])
    elif good and good[0]['their_verdict'] == 'unclear':
        unclear.append(good[0])
diff = [ours(r) - theirs(r) for r in both]
mid = median(diff)
print('PLATES THAT BOTH CAN READ: %d, within 6 minutes: %d. The log alone would fit on %d' % (len(both), sum(map(fits, both)), sum(away(0, r) <= 6 for r in both)))
print('  middle difference %.1f minutes, scatter %.1f' % (mid, 1.48 * median(abs(x - mid) for x in diff)))
for r in both:
    if not fits(r):
        rest = ['%s: %s at %s' % (q['our_source'], q['asteroids_that_agree'], q['our_minutes_after_log']) for q in PLATES[r['plate_label']] if q is not r]
        print('  not:', r['plate_label'], '| ours', r['our_minutes_after_log'], '| theirs', r['their_middle_minus_log_min'], '| our other readings', rest)
print('  unclear there, readable here:', [(r['plate_label'], count(r), ours(r)) for r in unclear])

# 2. the wrong hours
wrong = [L for L in PLATES.values() if decided(L[0]) and abs(theirs(L[0])) > 10]
two = [L for L in wrong if any(enough(r, 2) for r in L)]
three = [L for L in wrong if any(enough(r, 3) for r in L)]
yes = [L for L in two if any(enough(r, 2) and fits(r) for r in L)]
print('WRONG HOURS (more than 10 minutes): %d with a reading of ours, %d with two asteroids or more, %d of these agree' % (len(wrong), len(two), len(yes)))
print('  with three asteroids or more: %d, of these agree %d' % (len(three), sum(any(enough(r, 3) and fits(r) for r in L) for L in three)))
print('  of the %d, practice plates whose error we knew: %d' % (len(yes), sum(any(r['our_source'] == PRACTICE for r in L) for L in yes)))
print('  not:', [L[0]['plate_label'] for L in two if L not in yes], '| too few asteroids:', [L[0]['plate_label'] for L in wrong if L not in two])


def by_chance(r):
    "share of the 220 minutes searched that lie within 6 minutes of their middle or of a piece"
    return sum(away(x / 10, r) <= 6 for x in range(-1100, 1100)) / 2200


print('  expected by chance: %.1f with one reading each, %.1f with all of ours' % (sum(by_chance(L[0]) for L in two), sum(1 - (1 - by_chance(L[0])) ** sum(enough(r, 2) for r in L) for L in two)))

# 3. broken exposures
broken = [L for L in PLATES.values() if decided(L[0]) and L[0]['their_open_UT']]
two = [L for L in broken if any(enough(r, 2) for r in L)]
yes = [L for L in two if any(enough(r, 2) and fits(r) for r in L)]
mute = [L[0]['plate_label'] for L in yes if all(abs(ours(r)) <= 6 for r in L if enough(r, 2) and fits(r))]
print('BROKEN OR BEGUN AGAIN: %d with two asteroids or more, %d of these agree, not: %s' % (len(two), len(yes), [L[0]['plate_label'] for L in two if L not in yes]))
print('  of the %d, the log\'s middle fits our reading as well on %d: %s' % (len(yes), len(mute), mute))

# 4. how far can two asteroids be trusted? Plates that look as logged there
pairs = [r for r in ROWS if r['our_source'] == FIRST and r['their_verdict'] == 'as logged' and count(r) == 2 and enough(r, 2)]
print('TWO ASTEROIDS ONLY, first lot, plates as logged: %d, more than 6 minutes off: %d' % (len(pairs), sum(not fits(r) for r in pairs)))
other = [L for L in PLATES.values() if decided(L[0]) and L[0]['their_verdict'] == 'minutes off' and any(enough(r, 2) for r in L) and not any(enough(r, 2) and fits(r) for r in L)]
print('  a few minutes off there, ours elsewhere:', [(L[0]['plate_label'], count(r), ours(r), theirs(r)) for L in other for r in L if enough(r, 2)])
print('  three or more agree in a second lot, but not with them:', [(r['plate_label'], count(r), ours(r), theirs(r)) for r in ROWS if r['our_source'] == 'star list, other asteroids' and count(r) >= 3 and decided(r) and not fits(r)])
