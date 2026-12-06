# THE SUNDAY GLOBE — Sunday, 6 December 2026

[![News](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/Yami-euy/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/Yami-euy/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One newspaper front page summing up the world's news of **Sunday, 6 December 2026** — 31 verified stories from six continents in a single 1024×1024 image.

## The day

- **Lead story:** A truck tyre fire inside the Jikeng tunnel in Fujian, China kills 26 people.
- **Also leading:** Baloch militants storm the Reko Diq mine camp, killing eight workers and taking hostages · A US F-16 goes down off Oman as Iran says five tankers are on fire · Former Army major Nidal Hasan is executed by firing squad at Fort Hood, the first US military execution since 1961 · Israel says it has killed the military chief of Hamas in Gaza.
- **Across the page:** Twelve dead in Russian attacks with the Kaniv dam targeted · Gambians vote for president with glass marbles · US payrolls fell 6,000 in November · Australia's under-16 social media ban affects 1.5 million accounts · Papua's death toll rises to 62 · Bitcoin falls below $42,000 for the first time in three years · ESA's Gaia releases a 2-billion-star map · Mehndi joins UNESCO's heritage list · Isack Hadjar takes his maiden F1 pole in Abu Dhabi — and more.

## Stories on the page (31)

1. China — Tunnel fire kills 26 in Fujian (lead)
2. Pakistan — Baloch militants storm Reko Diq mine camp
3. Strait of Hormuz — F-16 down off Oman; Iran says five tankers on fire
4. USA — Hasan executed by firing squad at Fort Hood
5. Gaza — Israel says Hamas military chief killed
6. Ukraine — Twelve dead in Russian attacks; Kaniv dam hit
7. Gambia — Gambians vote by marble in the drum
8. USA — Payrolls fell 6,000 in November
9. Australia — Under-16 social media ban bites
10. Indonesia — Papua death toll rises to 62
11. English Channel — Three migrants dead in two days
12. Australia — Surfer killed by shark in New South Wales
13. Senegal — President visits Bargny families
14. China — Satellite missile interception tested
15. USA — TSMC breaks ground on fifth Arizona fab
16. USA — Nvidia delays 10-Q over control lapses
17. USA — Trump warns of 300% tariffs
18. Markets — Bitcoin falls below $42,000
19. Markets — US stocks to trade 23 hours a day
20. Science — Gaia releases 2-billion-star map
21. India — Mehndi joins UNESCO heritage list
22. Sport — Hadjar takes maiden F1 pole in Abu Dhabi
23. USA — Trump pardons jazz icon Billie Holiday
24. France — Tourist visas for Russians halved
25. Yemen / Saudi Arabia — Houthis threaten Riyadh tower and Aramco
26. Lebanon — Hezbollah launches campaign to defend itself
27. Israel — Eisenkot seeks to form government
28. Philippines — ICC witness: Duterte ran Davao police
29. USA — Chef dies in New York subway attack
30. Gaza — Floods swamp tent camps
31. UK — Spy chief: 600,000 Russians killed in Ukraine

Sources: Reuters, BBC, AP, AFP, Al Jazeera — every story reported on Sunday 6 December 2026.

## How it works

`render.py` draws `entry.png` locally with PIL (masthead, a drawn tunnel-fire illustration with a truck silhouette, a schematic six-continent map with story counts, four feature stories, a 6×5 story grid, an "about this page" box, and an "also today" ticker). `main.py` is a standard-library-only copier: it copies `entry.png` into `$MAKEFUN_OUTPUT_DIR/entry.png`, byte-identical on every run. No network, no third-party packages at run time.

Fonts (Liberation Serif/Sans, DejaVu Sans) are bundled in `fonts/` and loaded from the repo first, so the render does not depend on system fonts.

## Entry

- Competition: [Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206)
- Program: `main.py` (Python 3.13, standard library only)
- Output: `/output/entry.png` — 1024×1024 PNG, under 1 MiB
