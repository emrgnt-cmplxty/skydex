# Hours of UK Schmidt plates by a second clock: files and method

`python3 recount.py` counts every number of the note again from `readings.csv` (plain Python 3, no network, about a second).

## readings.csv

One row for each plate and reading, 1,452 rows, 1,352 plates.

- `our_source`:
  - "published places": asteroid places that Siding Spring published itself, kept by the Minor Planet Center and read from AstDyS. 903 plates, 539 of them with three asteroids or more.
  - "star list, 21 practice plates": nine plates from Wayde Lyle's list of wrong hours and twelve drawn by lot. We knew the nine errors. After this practice we changed the method once: the brightest object on the track counts, no longer the middle of all pieces.
  - "star list, first lot": plates within 20 degrees of the ecliptic that the published places don't settle. Read before we knew the page.
  - "star list, other asteroids": a second reading with other asteroids. 17 plates where the first count had given a time about 10 minutes or more off, and I6126 and I14961, asked for after we knew the page. In the count of 774 plates the first reading stands, whatever the second says. None of the 16 wrong hours needs the second one.
  - "star list, after reading the page": 28 plates that the page calls moved, broken, a few minutes off or of other length, and that we hadn't read from the star list. The rule for them was written after reading the page and after comparing the earlier readings. I19342 and I19365 were asked after the count, by the same rule; they aren't in `readings.csv`. Two asteroids each agree there, at +14.5 and +13.2 minutes (page: +15.2 and +11.8).
- `our_minutes_after_log`: middle of the exposure by the asteroids, in minutes after the middle by the telescope's log.
- `asteroids_that_agree`: how many lie within 6 minutes of it. `moved_tracks_most`: the most that agree on one of eight tracks moved 12 to 30 arcseconds sideways.
- `passes_our_rule`: "yes" (three asteroids or more, and fewer on every moved track) or "too few".
- `their_...`: from Maxime Alay-Eddine's `trail_times.csv` (CC BY 4.0). `their_open_UT` is filled in only where the exposure was broken or begun again. "Not in the table" means that the plate isn't in that file.

## Method

- **Star list.** The SuperCOSMOS Science Archive (Edinburgh) keeps every object measured on each plate. For up to six numbered asteroids a plate (seven on the practice plates), the brightest first, we take all objects of that plate within 3 arcseconds of the track and up to 110 minutes along it. An object drops out if another plate has one within 3 arcseconds, or if it is less than 1.5 times as long as wide although the trail should be longer than 8 arcseconds. The brightest one left gives the asteroid's time. The plate's time is the middle value of the largest group within 6 minutes. This step isn't in the program, because it needs the archive's objects.
- **Published places.** How far an asteroid stands from its orbit, divided by its speed, says how late the true time is. A place counts for a plate if its published time lies within 6 minutes of the start, middle or end by the log. So plates whose observers had corrected the hour can be missing here, and the readings lean toward the log.
- **Orbits.** Gaia DR4 (European Space Agency), carried to the date with the pull of the planets and 14 large asteroids.
- **Check.** Another agent measured all readings of the star list again, from the same objects with its own program, and got the same times.
- **Which asteroids count.** In the first lot at most six a plate, and none that is also in the second reading. This was settled after a first count, but before we knew Alay-Eddine's page. With all asteroids we had loaded it is 772 of 780 plates, with the same eight exceptions. The 16 of 17 and 18 of 19 stay.

## Notes on single plates

- **OR16650.** The rule took three published places for the log's times and gave -6.5 minutes. One of the three does have the log's times, and it stands 68 and 71 minutes early, as the page says. The other two stood at their places at 17:53 UT, the end of the exposure by the page (17:52).
- **OR14553.** Four published places fit 14:29 to 14:33 UT. That is the middle by the log and also the beginning by the page (14:31), so they decide nothing. Two asteroids of the star list give +32 minutes (page: +28).
- **I14416.** The two groups are +20.7, +20.8, +27.8 and -10.5, -10.5, -11.2 minutes. The archive often breaks a long trail and lists one piece, so the second group may be a first piece.
- **I9460.** Nine asteroids of both lots could be read, and six of them stand 18 to 37 minutes early, not at one common time. The page's author looked at this plate by eye and found the trail unbroken.
- **Two asteroids.** On the 84 plates of the first lot where exactly two agree and the page finds the exposure as logged, 18 readings are more than 6 minutes off. With three or more it is 5 of 218.

Table and text: CC BY 4.0. Program: Apache 2.0. Star list: SuperCOSMOS Science Archive, Wide Field Astronomy Unit, University of Edinburgh. Plates: UK Schmidt Telescope.
