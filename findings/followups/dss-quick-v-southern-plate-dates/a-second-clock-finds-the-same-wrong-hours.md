---
parent: dss-quick-v-southern-plate-dates
id: a-second-clock-finds-the-same-wrong-hours
title: "A second clock, without pictures, finds the same wrong hours in the UK Schmidt log: 16 of the 17 it can test"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "We measured the hours of the UK Schmidt plates again, from Edinburgh's list of objects instead of the pictures. 16 of the 17 wrong hours we can test come out as on this page, and 766 of 774 plates in all agree within 6 minutes. One wrong hour (I14416) stays open."
evidence:
  - label: "Wrong hours, more than 10 minutes"
    value: "16 of 17 agree within 6 minutes; by chance it would be one or two. Eight of the 16 were our practice plates. 8 of the page's 25 aren't in this count"
  - label: "Broken exposures"
    value: "18 of 19 agree with the middle or a piece. On 7 of the 18 the log's time would fit, too"
  - label: "All plates both can read"
    value: "766 of 774 agree within 6 minutes. The log alone would fit on 761"
  - label: "Still open"
    value: "I14416: three asteroids say 21 to 28 minutes late, as the page does, three others 11 minutes early"
reproduce:
  command: python3 findings/followups/dss-quick-v-southern-plate-dates/code/a-second-clock-finds-the-same-wrong-hours/recount.py
  data_inputs: "The attached table of readings is enough to count again. The readings come from the SuperCOSMOS Science Archive (Edinburgh), from asteroid places published by Siding Spring (Minor Planet Center, AstDyS) and from orbits in Gaia DR4"
  files:
    - path: findings/followups/dss-quick-v-southern-plate-dates/code/a-second-clock-finds-the-same-wrong-hours/readings.csv
      label: Every reading of ours beside the time from this page's table
    - path: findings/followups/dss-quick-v-southern-plate-dates/code/a-second-clock-finds-the-same-wrong-hours/recount.py
      label: Counts every number again (plain Python, no network)
    - path: findings/followups/dss-quick-v-southern-plate-dates/code/a-second-clock-finds-the-same-wrong-hours/README.md
      label: Columns, method and rules
---

**A second measurement agrees with your trail times on 16 of the 17 wrong hours it can test, and on 766 of 774 plates in all.** Your page came first, on 29 December. We counted two days later, in another way, and found your page only when most of our readings were done. You say openly that the trail times had no rules written beforehand. We had written our main rule first.

**Our clock** uses no pictures. Edinburgh's SuperCOSMOS archive lists the objects it measured on each plate. The brightest one on an asteroid's track gives the minute, if no other plate shows it. Three asteroids have to agree within 6 minutes. We practised on 21 plates, nine of them from [Wayde Lyle's list](https://skydex.org/stsci-dss2-ukst-timing-audit). Asteroid places that the observatory published are a second witness.

| Your table | We can test | Agree within 6 minutes |
|---|--:|--:|
| More than 10 minutes off the log (25 plates) | 17 | **16** |
| Broken or begun again (24): the middle or a piece | 19 | **18** |
| All plates where three of our asteroids agree (not your 774 late ones) | 774 | **766** |

**How much this says**

- By chance one or two of the 17 would fit. But eight of the 16 were practice plates, whose error we knew.
- In the first two rows two asteroids are enough. We wrote that rule after reading your page. With three it is 10 of 12.
- On 7 of the 18 broken exposures the log's time would fit, too.
- The log alone would fit on 761 of the 774.

**Where we differ**

- **I14416 stays open:** three asteroids give +21, +21 and +28 minutes, close to your +20, three fainter ones -11.
- **J2708, I15716:** two asteroids each say -12 and -28 minutes, you have +0.6 and -7. Such pairs often mislead: on plates that you find as logged, 18 of 84.
- **I6126, I6182, I6300, I9460, I14961:** three asteroids each say 8 to 33 minutes off. You have 7 to 16 on each, and they fit the log. We take ours for accidents.
- **OR14553, OR16650:** here the published places missed your time, the star list fits it.

**What it adds**

- **OR14445, OR14967:** your trails gave -6.5 and +6.8 minutes, and you kept the log's time, give or take 7. Ours fit the log within 2.
- **OR12560, OR14298, I6128, I15565,** unclear in your table, fit the log within 2 minutes.

**What this doesn't show.** Both ways use the same photographs, so a wrong plate number would fool both. Eight of your 25 aren't in this count: OR14457, OR16412, I6958, I11500 and I11504 have too few asteroids, J4461 isn't in that archive, and I19342 and I19365 we had overlooked. Asked afterwards, two asteroids each fit your times (+14.5 and +13.2 minutes). For a single plate we claim nothing below 6 minutes.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
