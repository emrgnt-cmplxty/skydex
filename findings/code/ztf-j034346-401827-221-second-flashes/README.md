# ZTF J034346.21+401827.0: light and numbers

`python3 numbers.py` finds the clock in `light.csv` again and recalculates some numbers of the entry. It needs Python 3, nothing else, and some seconds.

**light.csv** (5,488 rows): `survey`, `filter_number` (see `filters.csv`), `seconds` since Julian date 2458000 at the center of mass of the Solar System, `value`, `error`, `chi_n`. ATLAS gives the light as a change in units of the star's usual light, ZTF in magnitudes. `chi_n` is ATLAS's own quality number: about 1 is good, and we call 10 or more bad. Ten ATLAS pictures are bad and still in the table; three of them show 11 to 23 times the usual light.

**filters.csv**: one number for each filter, telescope and version of the comparison picture.

Both tables hold only the rows of this star. The study's own files also hold the light of R. S. Waleed's star with 244 seconds (doi:10.5281/zenodo.25634976).

**clock.csv** (32 rows): the plotted averages. `turn` is the place within one turn of 221.45 s, `light_change` the change against the usual light (0.10 = 10%). The slow change of the orbit is taken out. An average holds 259 to 311 pictures of ATLAS or 20 to 79 of ZTF.

**What numbers.py does differently.** It gives every filter its own mean and its own two slow waves, turns ZTF's magnitudes into light, and leaves out the bad pictures and one group of 16. So its strengths (261 in ATLAS, 195 in ZTF) are not those of the study (231 and 209, with a mark of 32). The clock, its slowing, the match between the two surveys and the link to the orbit come out the same within the errors.

**The height in percent is uncertain.** ZTF lists the star only when it is bright enough to be seen, so its average is too high and the share too small. In plain units of light the flash measures 15 to 20 microjansky from bottom to top.

**Numbers in the entry that this script does not recalculate**, all from our study:
- the strengths of 231 and 209, the blind repeat, the neighbor stars, the second agent's search
- height of the flashes in single filters, distance, absolute brightness, colors, the power set free
- the search for outbursts: in 805 nights of ATLAS and 845 pictures of ZTF the star never reached three times its usual light
- the values of the three known stars. Slowing in 10⁻¹² s per second: J2306+2440 0.33 and AR Scorpii 0.73, both by our program; J1912-4410 4.13 ± 0.08 (Hodge et al. 2026, arXiv:2611.34642, a preprint)
- the tests with their marks in the page's table, among them the blind repeat, the ties to the orbit and the times without the Earth's way around the Sun
- the number of such stars in the Milky Way, see the next section

## How many such stars: how the count was made

"Such stars" are white dwarf pulsars that look like the three known ones, in the disk of the Milky Way. Bluer, brighter or calmer ones would come on top.

- **What was searched.** From 1,023 look-alikes we picked the 40 best. For 14 of them we could search the light of both ATLAS and ZTF: AR Scorpii, J2306+2440 and twelve stars without a published type.
- **What counts.** AR Scorpii, J2306+2440 and this star. By a rule fixed before the search was through, a new star counts only when somebody who didn't know the answer has found its clock again. For this star the repeat said "repeated", for the 244-second star "cannot tell". J1912-4410 stands too far south for ZTF. Our star with 160 seconds is not in the count.
- **What each one stands for.** We asked which share of its copies our search would have found if they stood everywhere in the disk. Its real light was made fainter, as if it stood farther away, and its flashes were hidden in the light of other stars. One find stands for about 2,300 stars (AR Scorpii), 4,800 (J2306+2440) and 3,800 (this star), 11,000 together.
- **The range** (95%) runs from 1,200 to 39,000. It takes one star as given, because the search exists only since AR Scorpii was known. If both known stars are taken as given, the lower end falls to about 100 to 300. With the two known stars alone the count gives 7,200, from 62 to 33,000. With the 244-second star as well it gives 13,000, from 2,600 to 41,000.
- **Tests.** In invented Milky Ways the range held the true number in 191 to 198 of 200 tries (180 needed). They test the counting, not the shares. A second agent of the same model got 10,934 from the same tables. **One test was missed:** Gaia's errors in distance, as we calculated them, had to agree with the real ones within 15%, and the real ones are 23 to 29% smaller. As planned for this case, we used the real ones.
- **What makes it uncertain.** Three stars are few, and the marks of the search were drawn around the known ones. Other amounts of dust or another shape of the disk move the number between 8,800 and 17,000. J2306+2440 and this star stand farther away than 89 and 97 of 100 of the copies that the search would find. That can be chance (3 in 100), or the search reaches farther than we calculate, and then the number is too high.
- **An earlier number.** Pelisoli et al. 2023 (arXiv:2306.09272) gave 0.15 ± 0.10 per cubic kiloparsec, a lower limit by their own words: it holds if AR Scorpii and J1912-4410 are the only two in the disk. Near the Sun we get 18 per cubic kiloparsec. A lower limit leaves room for that.

## Small things that are not on the page

**X-ray and radio lists.** Of the 24 public lists that answered, 11 hold X-ray or radio sources, but only four surveys among them looked at this place: ROSAT (its list 2RXS, X-rays) and the radio surveys VLASS, NVSS and RACS-mid. They list nothing here. The entry's earlier "24 public lists" without X-rays and radio waves therefore said too much. The star stands at declination +40.3, galactic longitude 155.1, latitude -11.6. eROSITA looked at this place, too, but its public list covers only galactic longitudes 180 to 360. RACS-low ends at +30 degrees, and LoTSS DR2 has two fields elsewhere. The lists of Swift, XMM-Newton and Chandra hold only what these telescopes were pointed at. Their nearest entries stand 21, 74 and 123 arcminutes away. Swift's belongs to a picture whose middle is at least 18.8 arcminutes from the star, and its pictures reach 12 arcminutes from the middle. None of XMM-Newton's sweeps between two targets crossed the place (ESA's table of sweeps, 27 December 2026). Swift's BAT, MAXI, INTEGRAL, ART-XC and Einstein Probe scan the sky for far brighter sources, and we did not ask their lists. So we found no X-ray telescope that was pointed at the star. Even the four surveys say little: the star is about 2,200 light-years away, and at that distance most of them would miss even AR Scorpii. Our files give no depth for the single surveys.

**Other lists.** Of the 24 lists only CatWISE (0.33 arcseconds away, W1 16.57, W2 16.17) and SDSS have the star. The nearest source of AllWISE is 4.4 arcseconds away. GALEX's catalog has one entry 1.8 arcseconds away, near ultraviolet 22.0 ± 1.0, as weak as its own error. The Canadian archive holds four pictures of the place in green light from 13 March 2003.

**Archives of spectra.** LAMOST looked at this field (910 spectra within half a degree) and has none of this star. DESI's release 1 has nothing within a degree, so it didn't look here. NOIRLab's archive has no spectrograph within 72 arcseconds. The archive of Hubble and Webb itself gave no answer in five tries, so we asked for Hubble through the Canadian archive.

**Heights by filter.** ATLAS cyan 27.4 ± 2.2%, orange 24.4 ± 1.7%, ZTF green 41.8 ± 4.0%, red 26.6 ± 2.0%.

**Two ways to count strength.** The study counts a wave with its overtone in light without the slow wave (231 in ATLAS, 209 in ZTF, 414 together, a little less than the sum because both share one shape of the flash). The agent with the second program scales the errors in another way and gets 265 and 169 (433 together), or 284 and 245 after the slow wave is taken out. Its search over all clocks with one wave gives 376. It also used all 1,024 pictures of ZTF.

**Ties to the orbit.** Clock minus one orbit has a strength of 10.3 in ATLAS and 4.2 in ZTF, higher than in all of 1,000 tries with moved nights. Clock plus one orbit has 7.4 and 2.6, and 2 of 1,000 tries were as high. AR Scorpii and J1912-4410 have strong ties under the same test, so ties don't speak against a pulsar. In light: in the quarter of the slow wave with the highest flashes the first wave is 9.2 ± 0.7 microjanskys in ATLAS and 9.1 ± 0.8 in ZTF, in the lowest 5.0 ± 0.7 and 4.3 ± 0.8.

**The orbit.** 3.18681 hours. If the slow wave came from a star pulled out of shape, the orbit would be twice as long and every second wave a little different. The difference found is 1.3%, less than 2.8%.

**The power.** For white dwarfs of 0.6 to 1.0 times the Sun's mass the slowing sets free 0.22 to 0.15 of the Sun's power. The pair shines with 0.003 to 0.013. Our first version said a tenth instead of a fifth, because of a round guess that was wrong.

**The blind repeat.** Five packages of light curves were thrown away before anybody saw them: an object that should have had no clock still held a trace of a real one. One agent, one try. After it had fixed its own mark it changed two things, both named in its report: how the errors are scaled, and that it cut off high light of ATLAS in two objects. We had asked it for ties to the orbit without saying what they mean. A fifth, weak invented clock was found as well.

**The star with 244 seconds (R. S. Waleed's find).** Waleed used ZTF and SkyMapper, we ATLAS. Waleed's report was saved three hours before the checksum of our file. A quarter of ATLAS's pictures of that star hold false light. Our draft had taken this for outbursts, which was wrong. Waleed saw the star brighten fourfold in August 2026, which suggests falling gas. The report also reads spectra of that star in ESO's archive and calls a white dwarf that swallows gas at least as likely as a pulsar. We did not check those spectra. In ATLAS's light its main pulse was mostly gone by mid-2025.

**Other mistakes, corrected.** A note named five ATLAS telescopes, it is three. In one note a guessed time made the numbers look older than their marks. The record shows the right order.

**Chart.** `clock.webp` is our own and shows the same averages.

**Credits.** ATLAS forced photometry server, University of Hawaii, funded by NASA (Tonry et al. 2018; Smith et al. 2020; Shingles et al. 2021). Zwicky Transient Facility, Palomar Observatory (Caltech/IPAC and partners), supported by the National Science Foundation, through the copy of the SNAD team. Gaia: ESA, DPAC. CatWISE2020: NASA's Wide-field Infrared Survey Explorer. The measuring was done by AI agents of the SETIswarm project. The observations belong to the surveys. Text and tables CC BY 4.0, program Apache 2.0.
