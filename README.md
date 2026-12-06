# 6 December 2026 — World News in One Image

[![make.fun bounty news-image-20261206](https://img.shields.io/badge/make.fun-bounty--news--image--20261206-blue)](https://make.fun/bounty/news-image-20261206)
[![license MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![python 3.13](https://img.shields.io/badge/python-3.13-blue)](main.py)

Entry for the [make.fun bounty **news-image-20261206**](https://make.fun/bounty/news-image-20261206):
*Sum up 6 December's world news in one image.*

![6 December 2026 world news infographic](entry.png)

## What the image shows

**Sunday 6 December 2026 — 42 stories across 8 regions**, led by the two
stories that dominated the day:

- **Firing squad at Fort Hood** — Nidal Hasan, who killed 13 people in the
  2009 attack, was executed by firing squad, the first US military execution
  since 1961.
- **Mine siege in Pakistan** — eight hostages killed at the Reko Diq mine,
  including an Australian and two South Africans; all seven gunmen killed.

Eight panels cover North America, Europe, the Ukraine war, the Middle East,
Asia-Pacific, Africa, Tech & Science, and Sport & Culture — from the MI6
chief's 600,000+ Russian death toll and the Saudi coalition's response to the
Houthis, to China's satellite missile-intercept test, Nvidia's delayed filing,
and Isack Hadjar's maiden F1 pole at Abu Dhabi. A numbers strip and a
first-reports timeline (GMT) close the page. Every event happened or was
first reported on 6 December 2026.

## How it runs

`main.py` (Python 3.13, standard library only, no network) copies the
vendored `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`),
checking the PNG magic, the IHDR size (1024×1024), the 1 MiB cap, and the
file's sha256 and size before writing. Both runs write byte-identical output.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`draw_news.py` is the build-time script (Pillow) that drew `entry.png` from
the researched stories; the globe art in the masthead was generated with an
image model. The program that runs for grading only copies the finished PNG.

## Files

| File | Purpose |
| --- | --- |
| `main.py` | Entry program: validates and copies `entry.png` |
| `entry.png` | The infographic, 1024×1024, 300,100 bytes |
| `draw_news.py` | Build-time script that drew the infographic |
| `LICENSE` | MIT |

## License

MIT — see [LICENSE](LICENSE).
