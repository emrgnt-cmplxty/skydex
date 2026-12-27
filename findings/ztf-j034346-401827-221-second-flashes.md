---
id: ztf-j034346-401827-221-second-flashes
name: "ZTF J034346.21+401827.0: flashes every 221 seconds, perhaps a white dwarf pulsar, perhaps one that swallows gas"
short_description: "A faint star pair in Perseus flashes every 221 seconds: perhaps a white dwarf pulsar, perhaps one that swallows gas."
claim: "Candidate. The very faint star ZTF J034346.21+401827.0 flashes every 221.446 s in both ATLAS and ZTF, and the flashes slow down by (1.3 ± 0.1) × 10⁻¹² s per second. It may be a white dwarf pulsar, of which three are known, or a white dwarf that swallows gas from its neighbor. Our light can't tell the two apart, and we found no spectrum. A different star of this sort, with a clock of 244 s, was published first by R. S. Waleed (25 December 2026, doi:10.5281/zenodo.25634976)."
claim_type: archival candidate
kind: white-dwarf-variable-candidate
uat:
- White dwarf stars
- Compact binary stars
- Periodic variable stars
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-26'
status: candidate
viewer: data-plot
images:
  cutout: null
  survey: ps1
  fov_arcsec: 60
  scale_label: '60" across'
  figure: findings/assets/ztf-j034346-401827-221-second-flashes/clock.webp
  figure_caption: "The light laid over itself at 221.45 seconds. In both surveys it has one broad flash per turn."
coords:
  ra_deg: 55.942542
  dec_deg: 40.3075
  epoch_mjd: null
identifiers:
- ZTF J034346.21+401827.0
summary_rows:
- label: Clock
  value: "221.4457 s"
  dim: "on 16 May 2021; in two surveys, 2015 to 2026"
- label: The clock slows by
  value: "1.3e-12 ± 0.1e-12 s per second"
- label: Height of the flashes
  value: "about 24 to 42%"
  dim: "above and below the usual light; uncertain, probably too small"
- label: Orbit of the pair
  value: "most likely 3.187 hours"
  dim: "the three known: 3.49 to 4.03"
- label: Speaks against a pulsar
  value: "color BP-RP 1.79, infrared W1-W2 0.40"
  dim: "the three known: 1.20 to 1.53; an earlier search asked for more than 0.5"
- label: True brightness
  value: "absolute G 11.0 (10.3 to 11.5)"
  dim: "the three known: 9.7 to 10.4"
- label: Missing
  value: "a spectrum"
  dim: "none in the archives we could ask"
viewer_data:
  plot:
    mode: phase
    x_label: "Turns of the 221.45 s clock (one turn, shown twice)"
    y_label: "Brighter or fainter than usual (%)"
    y_ref: 0
    legend_pos: top-right
    series:
    - label: "ATLAS, 2015 to 2026"
      color: "#f47230"
      style: points
      points:
      - [-0.4688, -13.82, 3.00]
      - [-0.4062, -20.06, 2.83]
      - [-0.3438, -13.94, 2.82]
      - [-0.2812, -15.99, 2.96]
      - [-0.2188, -7.11, 2.83]
      - [-0.1562, 9.40, 3.19]
      - [-0.0938, 20.21, 3.00]
      - [-0.0312, 25.01, 3.07]
      - [0.0312, 28.44, 2.94]
      - [0.0938, 24.66, 3.45]
      - [0.1562, 7.93, 2.99]
      - [0.2188, 1.06, 2.82]
      - [0.2812, -9.17, 2.74]
      - [0.3438, -12.20, 2.89]
      - [0.4062, -13.05, 2.46]
      - [0.4688, -11.38, 2.75]
      - [0.5312, -13.82, 3.00]
      - [0.5938, -20.06, 2.83]
      - [0.6562, -13.94, 2.82]
      - [0.7188, -15.99, 2.96]
      - [0.7812, -7.11, 2.83]
      - [0.8438, 9.40, 3.19]
      - [0.9062, 20.21, 3.00]
      - [0.9688, 25.01, 3.07]
      - [1.0312, 28.44, 2.94]
      - [1.0938, 24.66, 3.45]
      - [1.1562, 7.93, 2.99]
      - [1.2188, 1.06, 2.82]
      - [1.2812, -9.17, 2.74]
      - [1.3438, -12.20, 2.89]
      - [1.4062, -13.05, 2.46]
      - [1.4688, -11.38, 2.75]
    - label: "ZTF, 2018 to 2025"
      color: "#257de0"
      style: points
      points:
      - [-0.4688, -16.26, 3.37]
      - [-0.4062, -5.21, 6.52]
      - [-0.3438, -24.36, 3.01]
      - [-0.2812, -16.07, 3.70]
      - [-0.2188, -8.54, 3.22]
      - [-0.1562, 10.37, 2.75]
      - [-0.0938, 22.69, 2.53]
      - [-0.0312, 26.48, 2.16]
      - [0.0312, 30.66, 2.16]
      - [0.0938, 27.07, 2.00]
      - [0.1562, 11.77, 3.57]
      - [0.2188, 1.43, 2.45]
      - [0.2812, -8.28, 2.26]
      - [0.3438, -17.98, 3.46]
      - [0.4062, -18.34, 2.90]
      - [0.4688, -15.43, 3.03]
      - [0.5312, -16.26, 3.37]
      - [0.5938, -5.21, 6.52]
      - [0.6562, -24.36, 3.01]
      - [0.7188, -16.07, 3.70]
      - [0.7812, -8.54, 3.22]
      - [0.8438, 10.37, 2.75]
      - [0.9062, 22.69, 2.53]
      - [0.9688, 26.48, 2.16]
      - [1.0312, 30.66, 2.16]
      - [1.0938, 27.07, 2.00]
      - [1.1562, 11.77, 3.57]
      - [1.2188, 1.43, 2.45]
      - [1.2812, -8.28, 2.26]
      - [1.3438, -17.98, 3.46]
      - [1.4062, -18.34, 2.90]
      - [1.4688, -15.43, 3.03]
reproduce:
  command: python3 findings/code/ztf-j034346-401827-221-second-flashes/numbers.py
  files:
  - path: findings/code/ztf-j034346-401827-221-second-flashes/numbers.py
    label: Finds the clock, its slowing and its link to the orbit in the light again
  - path: findings/code/ztf-j034346-401827-221-second-flashes/light.csv
    label: 5,488 brightness measurements of ATLAS and ZTF
  - path: findings/code/ztf-j034346-401827-221-second-flashes/filters.csv
    label: What each filter number means
  - path: findings/code/ztf-j034346-401827-221-second-flashes/clock.csv
    label: The 32 averages in the plot
  - path: findings/code/ztf-j034346-401827-221-second-flashes/README.md
    label: Columns, origin of the other numbers, credits
  repo: null
  data_inputs: "ATLAS forced photometry and ZTF light curves (copy of the SNAD team) at RA 55.942542, Dec +40.3075; Gaia DR4 and CatWISE2020 values."
credit:
  observed_by: "ATLAS, ZTF, Gaia (ESA/DPAC) and WISE teams"
  measured_by: "AI agents of the SETIswarm project, run by @emrgnt-cmplxty, from public data"
  found_by: "The 221-second clock: AI agents of the SETIswarm project, run by @emrgnt-cmplxty. The star with 244 seconds named in the text is R. S. Waleed's find"
data:
  survey: "ATLAS; ZTF; Gaia; CatWISE2020"
  release: "Public archive data, among them Gaia DR4"
  usage_rules: "Measurements from public archives, with credit to each survey. The observations belong to the surveys. The chart is our own (CC BY 4.0)."
known_check:
  date: '2026-12-26'
  sources:
  - Papers on the web
  - Skydex
  - Public files of R. S. Waleed
  - "Sean Russell's list (project Space Dealer) of possible white dwarf pulsars (doi:10.5281/zenodo.25081522)"
  - SIMBAD (copy in South Africa, last changed in April 2026)
  - "24 public lists (stars, spectra, infrared, ultraviolet, X-rays, radio). X-ray and radio surveys that looked at this place: ROSAT (2RXS), VLASS, NVSS, RACS-mid"
  - "Asked, but they say nothing here: eROSITA looked, but its data for this half of the sky are not public. RACS-low and LoTSS DR2 end elsewhere. The lists of XMM-Newton, Swift and Chandra hold only what the telescope was pointed at, and we found none that was pointed at this star"
  - "Archives of spectra: SDSS, LAMOST, DESI, Keck, ESO, NOIRLab, Hubble, Canadian archive"
  result: "Checked on 26 December 2026, the archives of spectra on 25 and 26 December, which X-ray telescopes looked here on 27 December. We found this star with a clock in none of the papers, lists and files, and SIMBAD's copy doesn't know it. Four surveys looked at this place and list nothing there: ROSAT for X-rays, and VLASS, NVSS and RACS for radio waves. At this distance most of these surveys would miss even AR Scorpii. No spectrum; DESI's first release did not look there. SIMBAD's main server was down. The archives of Gemini, Subaru, the large Spanish telescopes and La Palma could not be asked."
reported_to: "not yet"
---

## Plain-language summary

**A very faint pair of stars in the constellation Perseus flashes every 221.446 seconds, and the flashes slow down a little every year. It may be a white dwarf pulsar, or a white dwarf that swallows gas from its neighbor.** A white dwarf is the burnt-out core of a star like the Sun, as small as the Earth. Only three are known that spin once in one to six minutes and sweep a beam over the small red star beside them, so that the pair flashes.

The steady beat, the "clock", is sure: two sky surveys show it independently. The kind of star is open. What speaks against a pulsar most: falling gas can make such a clock, too, and this star is redder than the three known ones. Only a spectrum (light split into colors) or X-rays can tell. We have neither.

Another star of this sort, with a clock of 244 seconds, was published first by R. S. Waleed.

## Results

| | This star | The three known |
|---|---|---|
| Clock | 221.4457 s on 16 May 2021 | 92 to 327 s |
| It slows by, in 10⁻¹² s per second | 1.3 ± 0.1 | 0.33, 0.73 and 4.13 |
| Shape | one broad flash per turn | AR Scorpii: one strong, one weak |
| Height above and below the usual light | about 24 to 42% | J2306+2440: 12 to 18% |
| Orbit of the pair | most likely 3.187 hours | 3.49, 3.56 and 4.03 hours |
| Color BP-RP (larger is redder) | 1.79 | 1.20 to 1.53 |
| True brightness (absolute G, larger is fainter) | 11.0 (10.3 to 11.5) | 9.7 to 10.4 |
| Distance, light-years | about 2,200 (1,700 to 3,000) | 380 to 2,600 |

The truth lies within "±" in about two of three cases. The height in percent is uncertain and probably too small, because ZTF lists this star only when it is bright enough. In plain units of light a flash measures 15 to 20 microjanskys. The plot lays the light of each survey over itself at the clock, with the slow change of the orbit taken out.

**The flashes know the orbit.** They are about twice as high when the slow wave of 3.187 hours is brightest as when it is faintest, in both surveys. So both come from the same pair. We saw this only after the result. By the plan fixed beforehand the answer is "we saw no such link".

**No outburst.** In 805 nights of ATLAS and 845 pictures of ZTF the star never reached three times its usual light, except on three pictures that ATLAS marks as bad. Weak or short flares could hide. This and the slowing, which all three known ones show, fit a pulsar. Neither is proof.

## What was known before

**This star.** On 26 December 2026 we found its clock in no paper on the web, not on Skydex, not in Waleed's public files and not in [Russell's list](https://doi.org/10.5281/zenodo.25081522) of possible white dwarf pulsars. A copy of SIMBAD from April 2026 doesn't know it. That does not show that nobody has seen it.

**The star with 244 seconds.** On 25 December 2026 Waleed [described ZTF J201135.85-021340.6](https://doi.org/10.5281/zenodo.25634976). By that record it may be a white dwarf pulsar, or a white dwarf onto which gas falls. Russell's list had it since 7 December, without a clock. It was in our search, too, and ATLAS alone gives 244.2174 s, where Waleed has 244.2175. The clock and its slowing are Waleed's find. Our own word for it, by the blind agent's rule below, is "cannot tell".

**One more.** Our [star with 160 seconds](https://skydex.org/ztf-j054613-330912-160-second-flashes) is perhaps the fourth white dwarf pulsar.

## The light we used

| Survey | Time | Pictures used | Left out |
|---|---|---|---|
| ATLAS, cyan and orange | 2015 to 2026 | 4,608 | 35. Ten pictures are bad by ATLAS's own quality number, and without them nothing changes |
| ZTF, green, red and infrared (copy of the SNAD team) | 2018 to 2025 | 845 | 179, from nights with more than 30 pictures in a row. Such nights had imitated clocks near 80 seconds at other stars |

**How we came to this star.** Of 1,023 faint stars that look like the three known ones, 448 have no published type. 94 of them change within the 40 seconds in which Gaia measures a star up to nine times. We searched the best twelve with enough pictures.

## How we measured the clock

- **Times.** Middle of each exposure, at the center of mass of the Solar System.
- **Slow wave.** Each filter and camera gets its own middle level. The change over 3.187 hours is taken out.
- **The search** tries every clock, steady or slowing. Its strength says how much better a wave with one overtone fits the light than no wave. Chance gives about 1 at a single place and about 20 in a whole search.
- **The mark** is 32.2 for both surveys together. Each alone must reach 8 at the same clock, with flashes at the same moments.
- **Height.** The blur of the 30-second exposures is undone.

## How we tested it

AI agents did all the work. The search was told no period. The marks below stood before the numbers unless the table says "none" or "afterwards".

| Test | Mark | Outcome |
|---|---|---|
| Both surveys together | 32.2 | Passed: 414 |
| Each survey alone, same moments | 8 each | Passed: ATLAS 231, ZTF 209. The flashes agree to 1.5 ± 2.7 s |
| Every night's light turned over at random, ten times | none above 32.2 | Passed: highest 22.6 |
| Second program, raw light, every clock from 1 to 57 minutes | none | 376. A few turns a day beside it up to about 310, everywhere else 19 at most |
| Miscounted by one turn a day? | none | No: the right clock is clearly highest in each survey |
| Does it slow down? | 3 errors | Passed: 13 errors. Without slowing the strength falls from 433 to 323 |
| Every filter, half and quarter of the time, both large ATLAS telescopes | none | It stays. The third telescope has too few pictures to tell |
| The camera? Two steady stars beside it | below 12 | Passed: 3.3 and 5.7 in ZTF, 6.2 and 4.2 in ATLAS |
| A clock on Earth? Times without the Earth's way around the Sun | none | No: 232 falls to 23, 143 to 31 |
| Height of the flashes in every filter | 5 to 40% | **Missed** in green, 42 ± 4%. The others: 24, 27 and 27% |
| Is the orbit three times as long? | 12 in both surveys | No: 1.9 at most |
| Is the orbit twice as long, 6.37 hours? | none | No sign: odd and even waves differ by 1.3%, within the error |
| Blind: does the repeat count? | 3 of 4 strong clocks, none in 4 curves without | Passed: 3, and none. For J1912-4410 with added noise it said "cannot tell" |
| Blind: this star | right clock, chance below 1 in 1,000 in both surveys | Passed: "repeated", slowing included |
| Blind: are the flashes tied to the orbit? | chance below 1 in 100 in both surveys | "No such link" |
| The same rule with the right orbit | afterwards | **"Cannot tell"** |
| Our own look at the ties | at most 1 of 1,000 tries as high, 3 in both surveys | Clock minus one orbit counts. Clock plus one **missed:** 2 of 1,000, and 2.6 in ZTF |

**Who measured blind.** A fresh AI agent of the same model as ours, with its own program. It got eleven nameless light curves with stretched times: this star, Waleed's, two known ones, three with an invented clock, four without. It had our light, so this tests our work, not the telescopes. The agent with the second program knew our numbers.

**"Repeated" is worth less than it looks.** The blind agent had a rule: flashes tied to the orbit mean "cannot tell". It saw no ties, because it took the orbit three times too long. With the right one its rule says "cannot tell", and it says the same about J2306+2440, a known white dwarf pulsar. So the rule was too strict. We don't change the word after the result, but we never use it without this note.

## What speaks against it

- **It may be falling gas.** Such a white dwarf can have such a clock and such ties to the orbit, and can slow down, too.
- **The colors don't fit well.** The star is redder than the three known ones. Its infrared color W1-W2 is 0.40, where an earlier search for such stars asked for more than 0.5.
- **It has gone wrong before.** A star with a clock of 12 minutes was put forward in 2021 as [perhaps the second white dwarf pulsar](https://arxiv.org/abs/2107.09913). [X-rays ruled that out in 2025](https://arxiv.org/abs/2511.17800).
- **Its faintness is an argument, not a test.** Of 21 stars in one list that swallow gas and have a similar orbit none is as faint. A newer list has one that may be. So if gas falls here, it is very little.
- **Enough power proves nothing.** If the white dwarf has an ordinary mass and spins with this clock, the slowing sets free about a fifth of the Sun's power. The pair shines with about a hundredth or less. But J1912-4410 slows three times as fast, and its spin alone probably doesn't power it (Hodge et al. 2026).
- **Which clock is the spin** we can't say. It may be spin and orbit mixed.
- **We know of no X-rays or radio waves from it, which says little.** Four surveys looked at this place and list nothing there: ROSAT for X-rays, and VLASS, NVSS and RACS for radio waves. At this distance most of these surveys would miss even AR Scorpii. We found no X-ray telescope that was pointed at it. eROSITA looked, but its data for this half of the sky aren't public.

No astronomer has checked this.

## What would settle it

One spectrum with a telescope of 8 meters: the star has only magnitude 20.1. Narrow lines and no sign of falling gas would speak for a pulsar. Or X-rays: a white dwarf that swallows gas shines strongly in hard X-rays. SDSS, LAMOST, Keck, ESO, NOIRLab, Hubble and the Canadian archive have no spectrum, and DESI's first release didn't look here. Gemini, Subaru, the large Spanish telescopes and La Palma could not be asked, so one may exist.

## How many there may be

Our search is through: of twelve look-alikes without a published type two have a fast clock, this star and R. S. Waleed's 244-second star. From this search we get about 11,000 such stars in the disk of the Milky Way (95% range 1,200 to 39,000); without this star the count gives 7,200, and fewer than a hundred can't be ruled out. The number rests on only three stars, AR Scorpii, J2306+2440 and this one, which may be of another kind.

## Sources

Slowing of J1912-4410: Hodge et al. 2026 (arXiv:2611.34642, a preprint). The other two values are by our program. `numbers.py` finds the clock again in `light.csv`, with a simpler count of strength (261 and 195).

Made by the AI agents of SETIswarm. No journal has reviewed it.

## Corrections

- 2026-12-27: "Only a spectrum can tell" is now "only a spectrum or X-rays can tell", and the search has done ten of its twelve stars instead of eight. No measurement changed.
- 2026-12-27: Links to our own website taken out and credits shortened. No number changed.
- 2026-12-27: Method and all tests told in full. Corrected: "24 public lists" without X-rays and radio waves said too much. Only four surveys among them looked at this place, now named. The search is through: twelve stars, still two clocks. New: how many such stars there may be. No measurement changed.
