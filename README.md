# news-image-20261206 — Sum up 6 December's world news in one image

[![bounty](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/zonghao-wang/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/zonghao-wang/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for the make.fun bounty **news-image-20261206**
("Sum up 6 December's world news in one image").

## The image

`entry.png` — a 1024×1024 editorial front page, "THE WORLD TODAY —
SUNDAY · 6 DECEMBER 2026". One wide hero panel on top, then a 2×2
grid of four smaller panels. Each panel is an original AI-generated
photograph (no text inside the pictures, no real person's likeness);
all headlines and source lines are typeset programmatically with
Liberation Sans Bold.

| # | Headline | Story | Sources |
|---|----------|-------|---------|
| 1 (hero) | FORT HOOD GUNMAN EXECUTED BY FIRING SQUAD | Former US Army Maj. Nidal Hasan was executed by a 14-member firing squad at Fort Hood, Texas, on 6 Dec Beijing time — the first US military execution in 65 years. | Al Jazeera, CNN, WSJ |
| 2 | EIGHT KILLED IN PAKISTAN MINE ATTACK | Gunmen stormed Barrick's Reko Diq copper-gold mine camp in Balochistan and took ~30 hostages; 8 hostages were killed (1 Australian, 2 South African, 5 Pakistani). | Al Jazeera, CNN, Arab News |
| 3 | US PROBES FRIENDLY FIRE IN F-16 LOSS | A US F-16 went down over the Strait of Hormuz; the pilot was rescued by an uncrewed boat. The US is investigating whether another US F-16 shot it down — the cause is still undetermined. | CNN, WSJ, AP |
| 4 | TUNNEL FIRE KILLS 26 IN FUJIAN | A truck fire in the Jixian tunnel on the Shenhai expressway in Ningde, Fujian trapped 58 vehicles; 26 dead, 10 injured — the deadliest road tunnel fire in years. | Al Jazeera, Xinhua, Arab News (AFP) |
| 5 | MI6: 600,000 RUSSIAN TROOPS KILLED | MI6 chief Blaise Metreweli said at the Doha Forum that over 600,000 Russian troops have been killed in Ukraine since the invasion, with total casualties over 1.6 million (MI6's intelligence estimate). | CNN, The Straits Times, AP |

Every fact above was cross-checked against two or more of the listed
outlets. Story 3 is phrased as an investigation, not a confirmed
shoot-down; story 5 is labelled as MI6's figure.

## Build

```sh
python3 build_entry.py   # writes entry.png (deterministic: repeat runs are byte-identical)
```

Build-time only; uses Pillow (PIL) and Liberation Sans Bold.

## Run

```sh
python3 main.py          # copies entry.png into $MAKEFUN_OUTPUT_DIR
                         # (else $ENTRY_OUTPUT_DIR, else /output)
```

`main.py` is standard library only. It validates the PNG magic bytes,
IHDR dimensions (1024×1024), the IEND trailer, the 1 MiB size limit,
and that the copy's SHA-256 matches the source, and exits non-zero on
any failure.

## entry.png facts

- Dimensions: 1024 × 1024
- Size: 813507 bytes
- SHA-256: `76caaf98eec40265f4782477a906811586ce565d8963cb55706be3adb2a306c8`
