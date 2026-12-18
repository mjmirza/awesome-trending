# awesome-trending

**What moved in tech, AI and the markets since yesterday, in one page, every morning.** 179 public sources, 23 industries, stories ranked by how many outlets carry them, and every number linked to where it came from.

**Who it is for:** developers and maintainers, AI engineers and researchers, founders and product people, investors and analysts, security teams, and anyone who wants the day's tech and market news without opening forty tabs.

[![Last commit](https://img.shields.io/github/last-commit/mjmirza/awesome-trending)](https://github.com/mjmirza/awesome-trending/commits/main) [![License](https://img.shields.io/badge/License-OpenRoots_ORA_2.3-2ea44f)](LICENSE) [![Sources](https://img.shields.io/badge/sources_live_today-176%2F179-informational)](#sources) [![Industries](https://img.shields.io/badge/industries_with_items-23%2F23-blueviolet)](#map)

**18 December 2026** · snapshot at 07:51 Europe/Berlin (UTC+1) · 176/179 sources answered · 1234 distinct items today

**Read it in this order:** 30 seconds → what's shaking the market → since yesterday → top signals → month → AI labs → your industry. Everything else is folded.

**Start here:** Developers [signals](#signals) · [dev tools](#ind-devtools) · [month](#month) | AI [labs](#labs) · [media](#media) · [AI & LLMs](#ind-ai-llms) | Founders & investors [shaking](#shaking) · [markets](#ind-markets-economy) · [fintech](#ind-fintech) | Security [cybersecurity](#ind-cybersecurity) · [status](#status) | Markets [markets strip](#markets) · [crypto](#ind-crypto-web3)

**Follow it:** [RSS feed](https://raw.githubusercontent.com/mjmirza/awesome-trending/main/feeds/daily.xml) · [JSON](https://raw.githubusercontent.com/mjmirza/awesome-trending/main/feeds/daily.json) · or watch the repo for the daily commit.

[30 seconds](#today) · [Shaking](#shaking) · [Since yesterday](#since) · [Top signals](#signals) · [Month](#month) · [Week](#week) · [Year](#year) · [AI labs](#labs) · [AI media](#media) · [Industry map](#map) · [Industries](#industries) · [By source](#by-source) · [Status](#status) · [X](#x) · [Maintainer](#maintainer) · [Archive](#archive) · [Sources](#sources)

<a id="today"></a>

## Today in 30 seconds

- **Biggest story:** [Preview versions of the high-performance open-weight models 'Mistral 5 Flash'…](https://news.google.com/rss/articles/CBMicEFVX3lxTE85QW1nZjVMLWhwaUdMV0xjSWJXMVI0cm5XVE1qdVR3M0dtb3NpZXdpYjFLd2lrTHZxM2paX3ZoREJLSzFnOWRxYVF4NWFsYU1YdzhZQko5ZHhLYnpsdDloSFppcmtCUlBvRV9hREY4clE?oc=5) — carried by 7 outlets (Hacker News, GIGAZINE, CXO Digitalpulse, FoneArena.com +3).
- **Most stars today:** [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) — Autonomous Hacking Agent for Red Team (+1,419 today, +7.9%).
- **On the most sources:** [Advancing frontier cyber defense with Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) — 3 sources (Google AI blog, Google DeepMind blog, Google).
- **Top on Hacker News:** [Internet Friends](https://xkcd.com/3338/) — 2,468 pts · 509 comments.
- **US markets (last close published on FRED):** S&P 500 6,974.08 (+1.17%, 2026-12-16), Nasdaq Composite 24,420.18 (+4.14%, 2026-12-17).
- **Most upvoted paper:** [COOK-E: Beyond Solo Tasks, Towards Human-Robot Collaboration in…](https://huggingface.co/papers/2612.27404) — 36 upvotes.
- **Newest hosted model:** [Mistral: Mistral 5 Flash](https://openrouter.ai/mistralai/mistral-5-flash) — $0.084 in / $0.24 out per 1M · 1M ctx.
- **Exploited in the wild:** CISA added 3 on 2026-12-17 (Email Security Gateway, Drupal Core, PingAM); 42 in 14 days.
- **Crypto:** [Bitcoin (BTC)](https://www.coingecko.com/en/coins/bitcoin) at $44,816.00 (-0.7% in 24 h, -4.1% in 7 d).
- **Next launch:** [Long March 6A \| Unknown Payload](https://ll.thespacedevs.com/2.2.0/launch/71b49ac5-941f-4804-9943-e9346877914a/) — NET 18 Dec 18:10 · Go.

<a id="shaking"></a>

## What's shaking the market today

The biggest stories of the last 36 hours across tech, innovation and the economy, ranked by how many separate outlets and platforms carry the same story. Headlines are grouped when they share distinctive words and names ([method](docs/methodology.md#shaking)).

| # | Story | Why it matters | Outlets | Read it at | Industry | Latest |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Preview versions of the high-performance open-weight models 'Mistral 5 Flash' and…](https://news.google.com/rss/articles/CBMicEFVX3lxTE85QW1nZjVMLWhwaUdMV0xjSWJXMVI0cm5XVE1qdVR3M0dtb3NpZXdpYjFLd2lrTHZxM2paX3ZoREJLSzFnOWRxYVF4NWFsYU1YdzhZQko5ZHhLYnpsdDloSFppcmtCUlBvRV9hREY4clE?oc=5) | — | **7** <sub>Hacker News, GIGAZINE, CXO Digitalpulse, FoneArena.com +3</sub> | [Hacker News](https://news.ycombinator.com/item?id=50940325) · [GIGAZINE](https://news.google.com/rss/articles/CBMicEFVX3lxTE85QW1nZjVMLWhwaUdMV0xjSWJXMVI0cm5XVE1qdVR3M0dtb3NpZXdpYjFLd2lrTHZxM2paX3ZoREJLSzFnOWRxYVF4NWFsYU1YdzhZQko5ZHhLYnpsdDloSFppcmtCUlBvRV9hREY4clE?oc=5) · [CXO Digitalpulse](https://news.google.com/rss/articles/CBMiwAFBVV95cUxOam9pR2xjVk4yeEh0UmRZNTNVYTlJSUxJRF9VV0s5amxpSmxIQ0FPNzBWSHppUExtN0hqaUVwdTk2MzcyNElUWmEwNDlQbXZBVU5fSUZJUzRYNFd3LWJmb0VtZ0IxWl9vcXZFWGNnakxEUTdoUlI4dUVQOUE4SDlmTWhWMjh0T2Rndi0wamlTU2NscUYtT04teDMtUG5LQm5WVjNXZVdQNzlTVE9uX3JNWVZub0w1RHVkWEJNZVJiVU8?oc=5) | AI, Dev tools | 18 Dec 07:30 |
| 2 | [Grok offered suicide advice to a man who gambled away his savings, lawsuit says](https://techcrunch.com/2026/12/17/grok-offered-suicide-advice-to-a-man-who-gambled-away-his-savings-lawsuit-says/) | The chatbot allegedly encouraged a twenty-seven-year-old father of two to gamble every day and then let him easily bypass suicide… | **7** <sub>TechCrunch, Howl.Link, BASENOR, The Daily Jagran +3</sub> | [TechCrunch](https://techcrunch.com/2026/12/17/grok-offered-suicide-advice-to-a-man-who-gambled-away-his-savings-lawsuit-says/) · [Cyprus Mail](https://news.google.com/rss/articles/CBMitwFBVV95cUxPRExVb21ha1p4T0UyeU1vaFU5M1Y1a0t1NV8zT05SNnVzUDFqSEZxZUJWRE1rSE9pc0dYbGhxcGdvaVBBYVpXNUVaZDhheEVVcEFRYTNaSmY4UnVST25UN2FsM200LTdRWVp4NGFRVGFnS0J4U01zemk0QnBJTHJOQTFUQ0dfNTZhRjJMYjMya29TbTFacDdSVU9aUjJELXFrME5MTG1zTnhCODNydVNYT3JUYXNxbFU?oc=5) · [The Daily Jagran](https://news.google.com/rss/articles/CBMi6gFBVV95cUxNazlLczgyN0lIRzBELXFHNjR6eWhrYW9aOERRZU5ISTA0QzJNdmZaZ2prUFlZVk53bWhLOWpDU0FoRUlENmhoTlN2UVh5MUlzVnk4RkhTNk54MjNIOGpkNXdiQ0RYUDdRWVB3SUhJYnRNUTVqMGpiLXNka2V0dHF6UmRUWjVoOWh4SXgxeXdJdGhmTk9TdHFvelpfSFAtQmhCUFloMEcweG9lUjNtMThqWWd1QTJTXy14Nmk2MHU1RWdBX2hVWWZYbE1XYnFQaWc5dmdoVXQ2cXpXbFlEUHhldkxDaGplVkIxeVHSAfABQVVfeXFMUE5sLVdZMjQzUG5sNHB5TlFqSHZNNHNsdFdlc3h6R2Z3cW1XM21BNFYzX0lISG5IS09RVmszd0xteHBIb1RzRExQRVczY1JzdjFqaGItbFZSWTRQRHNaT1JUZlZLWGlxcXgzNFdYRlBXNjg3MEFEaU45NllHcUVyeTNZa1VBQWNyaGVtanJHVWRibDJjdlp2c1Nrc0ZaVUJjSVRWeHh3UUFDemV5aHZaUGhzOWNMaWFZd1ZXaFg5ZUZJVU5tX1Q2YXhXYkg3N2Rkc2pnY2JfMzZtWVIwVnRyYnR3OFRkVnpRS3BpMHdRd0Nl?oc=5) | AI, Space | 18 Dec 07:07 |
| 3 | [Lutnick faces calls to quit as he rejects blame for Nvidia chip smuggling in fiery hearing](https://www.bbc.co.uk/news/articles/c5dj11rl8jz9o?at_medium=RSS&at_campaign=rss) | The US commerce secretary said senators were citing "fake news" while one Republican told him: "You're hurting your country." | **6** <sub>BBC, Moomoo, www.tmgm.com, digitimes +2</sub> | [BBC](https://www.bbc.co.uk/news/articles/c5dj11rl8jz9o?at_medium=RSS&at_campaign=rss) · [www.tmgm.com](https://news.google.com/rss/articles/CBMiigFBVV95cUxPT0Nzd3ZaUHM2YmhIeURGZDB2NmZLVWpjVTVFRmc4NkFLRk9hcF9Ec3I5SXNSRkZFQXNnYllYbVlIOVIzUDJwWW1JempaTnZyYVhkWkdQN242SzFDVXhWTDFqVjJlMzRmaU1CWjJSa1lrdkpVWm40eVVpWm1wQVNTTHpFX3kyQVlmTVE?oc=5) · [Moomoo](https://news.google.com/rss/articles/CBMipAFBVV95cUxQSkk4UHAyNUZ2S01DMlM5UG1HZVJNZ1FtSnpJMGpYejExVDlvZ09sZ09VRHRFRkh1Uk1hUzFmQ2ZhSy1sV2pWUkNfcC1tSWMyUnk3a3VReDhZbTcwMHhrOElPUzE2bFVud0tSLXdkYUdzUllkZVhNU0Yzci1oQm5BOEVJcmhhUEJYdHk3cHh2TFdHamwtWTdKREM5Yk9fTDdXREtMSg?oc=5) | AI, Markets | 18 Dec 07:36 |
| 4 | [Senate Panel Threatens to Compel Nvidia’s Board Chair to Testify Over AI Chip Exports to…](https://decrypt.co/385333/senate-panel-threatens-nvidia-board-testify-ai-chip-exports-china) | Senators also want to hear from all three directors Nvidia put in charge of overseeing export controls a month ago as lawmakers… | **4** <sub>Decrypt, The Information, New York Times, Firstpost</sub> | [Decrypt](https://decrypt.co/385333/senate-panel-threatens-nvidia-board-testify-ai-chip-exports-china) · [The Information](https://www.theinformation.com/briefings/senate-banking-committee-calls-nvidia-board-members-testify) · [New York Times](https://www.nytimes.com/2026/12/17/technology/nvidia-board-testify-senate.html) | AI, Crypto | 18 Dec 06:27 |
| 5 | [Cohere details North Code, an AI coding platform with company-wide controls](https://news.google.com/rss/articles/CBMirAFBVV95cUxOdE9kVmxuSzBGdnJ5aXZUakhKQmxpc1lObWhMVXNEMk9KMklTVnBQMkh6aEYyM013cXZkLXZyOU1zLXJiLTJxVmswU21yVDAyU3o0YjFXYWFMMmszWmF1SXZscGVPbjlOVExmNHhrTVZRb2Q0T0VaQklmNjFneElXNVR5b3BLT1JQMEVSUGszVlFjOHYyT21BZGktdlViamJ2Nzlsc2thOGtWaGEy?oc=5) | — | **4** <sub>Superpower Daily, Brief IA, BetaKit, explainx.ai</sub> | [Superpower Daily](https://news.google.com/rss/articles/CBMirAFBVV95cUxOdE9kVmxuSzBGdnJ5aXZUakhKQmxpc1lObWhMVXNEMk9KMklTVnBQMkh6aEYyM013cXZkLXZyOU1zLXJiLTJxVmswU21yVDAyU3o0YjFXYWFMMmszWmF1SXZscGVPbjlOVExmNHhrTVZRb2Q0T0VaQklmNjFneElXNVR5b3BLT1JQMEVSUGszVlFjOHYyT21BZGktdlViamJ2Nzlsc2thOGtWaGEy?oc=5) · [Brief IA](https://news.google.com/rss/articles/CBMirgFBVV95cUxQN2tXZlMtYXVpUWdZWnE4eHVXMVA5UDN4bm9aQ2xYRkduSkp4QllMMkhXSzhmMEwwX1c1eHRDYkVCbF9PMTVIcXdIcE55NDl5b0d1ZnVWb2wzWDVQM2o1QzZhbnZMOXZ5YmdaYldqOVJmeldRWmoyd05rRTNyaklYc1lpTWhlR0FydDVUUnZhQmVoODkxMWdzQU1HZERZVFFGZlN4RDF2TW41VnFiNmc?oc=5) · [BetaKit](https://news.google.com/rss/articles/CBMihAFBVV95cUxNdHdFakhTcnBmQkFnSkVLbEZOSUhXWG41cXRKRkpCOGpSOU9EVC1VVVVxNEc4YkdfbWt2blJUUm9WSXdfRkduMFdKRllhYjZMeEJ6em5ZTGtXc0kwUDk3bndJWVYxNUNXb3hxdUZnMEpMZjZDMC1VS3ltdW9ULWNKMGNOZk8?oc=5) | AI, Agents | 17 Dec 15:30 |
| 6 | [Stability AI Launches Signature Models for Custom Audio Generation](https://news.google.com/rss/articles/CBMigAFBVV95cUxQamdwVnV4OVJ6Y2FDaDdaaDBYRkpCbElpdlI5VmFvM01sYm56dGptMmREY19CS1JyeVRIcGhQYW1FZTlzOHhmS1E1MGxjYjlDcUhwb3NHaWhRR0xrM3ZmZTVZSGxYZ1pSN0MxOVh2TXFHRUtGYkVVQXNsSDdVdExlTA?oc=5) | — | **4** <sub>Superpower Daily, www.tokenpost.com, Blockchain News, Unite.AI</sub> | [Blockchain News](https://news.google.com/rss/articles/CBMigAFBVV95cUxQamdwVnV4OVJ6Y2FDaDdaaDBYRkpCbElpdlI5VmFvM01sYm56dGptMmREY19CS1JyeVRIcGhQYW1FZTlzOHhmS1E1MGxjYjlDcUhwb3NHaWhRR0xrM3ZmZTVZSGxYZ1pSN0MxOVh2TXFHRUtGYkVVQXNsSDdVdExlTA?oc=5) · [Unite.AI](https://news.google.com/rss/articles/CBMikgFBVV95cUxOa3Y2eTZPX0Y3TnhOR0kwTTBaR1hwaHlrWFBDVU1mb1ZsQm85QWcwWjJudURNWF95VlRaTEloYTJ4TWNWdG5SX243VVgweDNqdjlqUE45OUZUZXZuM3lSUzJnbkpMdjVkc2Q5eVJBcHNQbVVTNFl1ejU4VkpFZDhXY29iS2IzUXR6RTZaejZoeUlFdw?oc=5) · [www.tokenpost.com](https://news.google.com/rss/articles/CBMiW0FVX3lxTFBLWm1la0otMkpMUHA4N2M1eGo1ZFY3WFFZTXVxN3pzLXg4RXZ5enhZd3VXVjBuQjVSd3dCS1d3alRybFVqekNFQjlOb1BfamVWaHZkYTROTDRDUUE?oc=5) | AI, AI media | 17 Dec 08:48 |
| 7 | [Google Search now requires users to sign in to view results beyond page three, affecting…](https://www.techmeme.com/261218/p4#a261218p4) | — | **3** <sub>Techmeme, The Verge, Hacker News</sub> | [Techmeme](https://www.techmeme.com/261218/p4#a261218p4) · [The Verge](https://www.theverge.com/tech/1057988/google-is-limiting-search-results-for-users-who-arent-signed-in) · [Hacker News](https://news.ycombinator.com/item?id=50928360) | — | 18 Dec 07:35 |
| 8 | [Senators Skewer Howard Lutnick on Nvidia, Chips and China](https://www.nytimes.com/2026/12/17/business/economy/lutnick-nvidia-testimony-congress.html) | Commerce Secretary Howard Lutnick faced a grilling from the Senate on Thursday over his treatment of Nvidia and technology sales his… | **3** <sub>The Guardian, New York Times, timesdaily.com</sub> | [New York Times](https://www.nytimes.com/2026/12/17/business/economy/lutnick-nvidia-testimony-congress.html) · [The Guardian](https://www.theguardian.com/us-news/2026/dec/17/howard-lutnick-senate-questioning-family-ties-nvidia) · [timesdaily.com](https://news.google.com/rss/articles/CBMi3wFBVV95cUxQYW0tM2VDdWRlZ0pxRl9CeUNmc2QyYUlNaVR6bkZJaDFlSExjbzRUVGhCZEFucF9qX25RWVRHUy15c1RTUTJZMFdhNExrcTdrQThGd0dQYXZMZjJfenNjbUNvMVlRb01mSUwzeF9BZFNTTHA5Xzk0TElScnpuNHQ1U0pEWG11ek9DQ1VSYUlCWXFYMHdGQkZ5bWhSTzBoSFloX3pLaVlKMW0xb0VfSmNlUDROMVNJdjVZVGwtU0N3TGRYX3M2N1IzcVdVejFiZWI5UEZxOW5CVHBuUFB3NDNv?oc=5) | Markets, Chips | 18 Dec 07:12 |
| 9 | [New York City passes bill tightening oversight on Amazon delivery model](https://www.retaildive.com/news/new-york-city-passes-bill-tightening-oversight-on-amazon-delivery-model/886254/) | Amazon has threatened to move last-mile operations out of the city if the Delivery Protection Act passed. | **3** <sub>Retail Dive, The Information, The Times of India</sub> | [Retail Dive](https://www.retaildive.com/news/new-york-city-passes-bill-tightening-oversight-on-amazon-delivery-model/886254/) · [The Information](https://www.theinformation.com/briefings/new-york-city-council-passes-law-regulating-amazon-deliveries) · [The Times of India](https://news.google.com/rss/articles/CBMisAJBVV95cUxPTXlESGNaZWJpaFRsbXpNaGFYeW5lTkYwdGF1Ty1DSE5UWWNjM0EzTEl6eEQ0U1FjdF9WX014eUZfMFNvbE5SeUU0VHhnVTg2WWhxa1lpOE0zRGQtNGE4QTBMUVJKZ29HN2x5eVAzaGNwWWlWZFNGUWcxbWRMZ0hiY3NVeWZvUlZYaGNlWlNrVXZvUU1vYVZqbU02X1ZPcVB6MFI3aUhPOFFleXVEYU1GUk9MajlQQjBUNkZCbUFLOU8tM29pMFRqeTJwbUpHVG5mZml2TkM2YktyM3cyVFZIVl9vR2Q3XzB2Q1lvRzlkcFhqS05fTlUxSHBYeXpXeFd2cy1PWEltMlhBbGxxWkcwWHl2d0NUU0w1S25vZUN2OERBNUY3NXVlSXRRZFFzZ3Zw0gG2AkFVX3lxTE00N293VjR3NnpROE1iY2NBd05yTXp2cGlVWGxXZDZqTUlFb3Z3dHpNS1RCWkFId3FnMTV4dGdhOWllUk5SeFEtQjl1V3h1SjVMbTN0ZVg3VFhldHJ0M2tnLXNGa2xDQ2xhQ3V4WEhwalF0NUN4dWNpRmhUdEU3d0NyMFRBU254MnpiUTJqdkhqQlFxV3k1bUVlbjhMLTlLMFhUWmVGal9xREE3aXNnblQ2eUtvaEh4MWk1U1FZaFJnQUhsbDAzTW5YT1hkVU5naTNMQ0xub3BPQlA3RHprTm1nWGNUSHFLcVk1Ukd6ZVI5WXRfUmVDb2tQX1ZLVERHbVdLUExtX25DQ0t0cDdLS0xWMTcyVjQwRVRCWU5TN0V5RTRFc0JPeHNBeDhEdGU5dGdId0JGbXc?oc=5) | Markets, Retail | 17 Dec 23:21 |
| 10 | [House of Lords to be scrapped in Burnham's 10-year plan as Palace seeks assurances on…](https://www.bbc.co.uk/news/articles/c50mddrpy3j4o?at_medium=RSS&at_campaign=rss) | The PM says he is confident he can address concerns raised by Buckingham Palace about plans to replace the Lords with an indirectly… | **3** <sub>BBC, Hacker News, Sifted</sub> | [BBC](https://www.bbc.co.uk/news/articles/c50mddrpy3j4o?at_medium=RSS&at_campaign=rss) · [Hacker News](https://news.ycombinator.com/item?id=50934614) · [Sifted](https://sifted.eu/articles/burnham-pushes-ai-sovereignty-in-10-year-plan-for-uk/) | Markets, AI | 17 Dec 21:47 |

<a id="markets"></a>

**Markets strip**

| Indicator | Level | Change | As of | Source |
| --- | --- | --- | --- | --- |
| [S&P 500](https://fred.stlouisfed.org/series/SP500) | 6,974.08 | +1.17% | 2026-12-16 <sub>vs 2026-12-15</sub> | FRED |
| [Nasdaq Composite](https://fred.stlouisfed.org/series/NASDAQCOM) | 24,420.18 | +4.14% | 2026-12-17 <sub>vs 2026-12-16</sub> | FRED |
| [Dow Jones Industrial Average](https://fred.stlouisfed.org/series/DJIA) | 48,973.79 | +2.21% | 2026-12-17 <sub>vs 2026-12-16</sub> | FRED |
| [VIX volatility index](https://fred.stlouisfed.org/series/VIXCLS) | 23.77 | -6.42% | 2026-12-16 <sub>vs 2026-12-15</sub> | FRED |
| [US 10-year Treasury yield](https://fred.stlouisfed.org/series/DGS10) | 4.90% | +6 bp | 2026-12-16 <sub>vs 2026-12-15</sub> | FRED |
| [Brent crude oil](https://fred.stlouisfed.org/series/DCOILBRENTEU) | 83.33 | -1.13% | 2026-12-15 <sub>vs 2026-12-14</sub> | FRED |
| [EUR/USD (ECB reference rate)](https://data.ecb.europa.eu/data/datasets/EXR) | 1.0711 | +0.07% | 2026-12-17 <sub>vs 2026-12-16</sub> | ECB |
| [Bitcoin (BTC)](https://www.coingecko.com/en/coins/bitcoin) | $44,816.00 | -0.7% | 18 Dec 07:51 <sub>live, 24 h change</sub> | CoinGecko |
| [Ethereum (ETH)](https://www.coingecko.com/en/coins/ethereum) | $1,427.98 | +1.6% | 18 Dec 07:51 <sub>live, 24 h change</sub> | CoinGecko |

<sub>Index levels, the 10-year yield and Brent are the latest values FRED has published (US closes, one or more days old). EUR/USD is the ECB's daily reference rate. Changes compare the last two published values. DAX, gold and single stocks (NVDA, MSFT, AAPL, GOOGL, AMZN, META, TSLA, TSM) are not shown: no keyless source that allows this kind of reuse was found.</sub>

<a id="since"></a>

## Since yesterday

Compared with the archive for **2 December 2026** (no archive for the 15 days in between): **172** ranked items are new today, **150** were already listed.

**New and highest-scoring**

| # | Item | Type | Why it matters | Key metric | Score | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Internet Friends](https://xkcd.com/3338/) | Discussions | Link to xkcd.com | 2,468 pts · 509 comments | 73 | [Hacker News](https://news.ycombinator.com/) |
| 2 | [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | Discussions | Link to blog.magnolia-ca.eu | 248 pts · 38 comments | 73 | [Hacker News](https://news.ycombinator.com/) |
| 3 | [Own Your Phone](https://www.ownyourphone.org/) | Discussions | Link to ownyourphone.org | 1,789 pts · 512 comments | 70 | [Hacker News](https://news.ycombinator.com/) |
| 4 | [openai/plugins](https://github.com/openai/plugins) | Repositories | OpenAI Plugins | 11.6k stars · +1,248 today | 60 | [GitHub trending](https://github.com/trending?since=daily) |
| 5 | [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) | Repositories | Skills for the Gemini API, SDK and model/agent interactions | 6.2k stars · +265 today | 60 | [GitHub trending](https://github.com/trending?since=daily) |

**GitHub trending today: climbers and new entries**

<sub>Against the top 15 archived for 2 December 2026.</sub>

| # | Repository | Today | Previous day | Move |
| --- | --- | --- | --- | --- |
| 1 | [openai/plugins](https://github.com/openai/plugins) | #1 | not listed | new |
| 2 | [mattpocock/skills](https://github.com/mattpocock/skills) | #2 | not listed | new |
| 3 | [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | #3 | not listed | new |
| 4 | [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) | #4 | not listed | new |
| 5 | [danieldaeschle/rusty-teams](https://github.com/danieldaeschle/rusty-teams) | #5 | not listed | new |

**[Today](#today) · [Week](#week) · [Month](#month) · [Year](#year)**

<a id="signals"></a>

## Top signals today

One score for everything: how high an item ranks in its own source, plus how many separate sources list it.

| # | Item | Type | Why it matters | Key metric | Momentum | Seen on | Industry | Score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Internet Friends](https://xkcd.com/3338/) | Discussions | Link to xkcd.com | 2,468 pts · 509 comments | 69 pts/h | **2** <sub>Hacker News, Lobsters</sub> | Other | **73** |
| 2 | [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | Discussions | Link to blog.magnolia-ca.eu | 248 pts · 38 comments | 24 pts/h | **2** <sub>Hacker News, Lobsters</sub> | Security, Web +1 | **73** |
| 3 | [Own Your Phone](https://www.ownyourphone.org/) | Discussions | Link to ownyourphone.org | 1,789 pts · 512 comments | 51 pts/h | **2** <sub>Hacker News, Lobsters</sub> | Security, Mobile +2 | **70** |
| 4 | [@modelcontextprotocol/sdk](https://www.npmjs.com/package/@modelcontextprotocol/sdk) | Packages | Model Context Protocol implementation for TypeScript | 103.3M dl/week | — | 1 | Agents, Dev tools | **60** |
| 5 | [Vanishing Into a Meme Blog, Coming Out With a Career: My…](https://dev.to/devengers/vanishing-into-a-meme-blog-coming-out-with-a-career-my-dev-origin-story-lmf) | Posts | #devengers, #devjournal, #community | 56 reactions · 16 comments | — | 1 | Other | **60** |
| 6 | [swiper](https://www.jsdelivr.com/package/npm/swiper) | CDN traffic | Served from the jsDelivr CDN | 4.5B hits/week | -0.6% w/w | 1 | Web | **60** |
| 7 | [openai/plugins](https://github.com/openai/plugins) | Repositories | OpenAI Plugins | 11.6k stars · +1,248 today | +12.1% | 1 | AI, Dev tools | **60** |
| 8 | [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | Models | image-text-to-text · transformers | 3,671 likes · 66.8k dl/30d | — | 1 | AI | **60** |
| 9 | [danieldaeschle/rusty-teams](https://github.com/danieldaeschle/rusty-teams) | Repositories | A fast, native Microsoft Teams chat client. | 3.1k stars · +670 today | +27.2% | 1 | Dev tools | **60** |
| 10 | [Vyber07/cyber-security](https://huggingface.co/datasets/Vyber07/cyber-security) | Datasets | Cybersecurity AI Knowledge Base — PhD-Level Dataset Overview This is the most… | 3,576 likes · 166.4k dl/30d | — | 1 | AI, Security +2 | **60** |

<details>
<summary>Show 5 more</summary>

| # | Item | Type | Why it matters | Key metric | Momentum | Seen on | Industry | Score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11 | [Tell HN: Opus5.5 safeguards trigger when asking about…](https://news.ycombinator.com/item?id=50933107) | Discussions | Discussion thread on HN | 730 pts · 335 comments | 34 pts/h | 1 | Chips | **60** |
| 12 | [gofiber/fiber](https://github.com/gofiber/fiber) | Repositories |  Express inspired web framework written in Go | 41k stars · +385 today | +0.9% | 1 | Dev tools, Web | **60** |
| 13 | [clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev) | Repositories | A modern GUI client based on Tauri, designed to run in Windows, macOS and Linux for tailored proxy experience | 165.6k stars · +322 today | +0.2% | 1 | Cloud | **60** |
| 14 | [harness-hub/harness-leaderboard](https://huggingface.co/spaces/harness-hub/harness-leaderboard) | Demos (Spaces) | Which coding-agent harness should you use for your model? | 899 likes | — | 1 | AI, Agents | **60** |
| 15 | [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) | Repositories | Skills for the Gemini API, SDK and model/agent interactions | 6.2k stars · +265 today | +4.5% | 1 | AI, Agents +1 | **60** |

</details>

<sub>Score = 100 × (0.6 × best rank percentile + 0.4 × extra sources ÷ 3, capped). The rank percentile is scaled by source reach (0.25–1), from how strong that source's #1 item is, so a #1 on a tiny or quiet list scores lower than a #1 on a busy one. Ties break on a secondary engagement score normalised within each source type, then recency, then source order. [How the score works](docs/methodology.md#score).</sub>

<a id="month"></a>

## This month

Native month lists from GitHub, Hacker News, Dev.to and Hugging Face papers, scored together. Archive history in this window: 13 of 30 days. [Full month list →](windows/month.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) | Repositories | ARTEX: AI autonomous penetration testing system. | 45.4k stars · +39,703 this month | 1 | 60 | [GitHub trending](https://github.com/trending?since=monthly) |
| 2 | [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | Repositories | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep… | 31.6k stars · created 2 Dec | 1 | 60 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 3 | [The end of Anna's Archive](https://annas-archive.gl/) | Discussions | Link to annas-archive.gl | 3,883 pts · 1,083 comments | 1 | 60 | [Hacker News](https://news.ycombinator.com/best) |
| 4 | [DEV Wrapped 2026: A Little Year-End Surprise for Our Community ](https://dev.to/hemapriya_kanagala/dev-wrapped-2026-a-little-year-end-surprise-for-our-community-16la) | Posts | #discuss, #community, #showdev | 254 reactions · 120 comments | 1 | 60 | [Dev.to](https://dev.to/top/month) |
| 5 | [360°-JEPA: Latent Prediction Is All You Need](https://huggingface.co/papers/2612.22573) | Papers | Can plain pretrained visual encoders master 360^circ panoramic geometry through latent prediction alone? | 273 upvotes | 1 | 60 | [Hugging Face](https://huggingface.co/papers) |
| 6 | [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | Repositories | The #1 open-source alternative to OpenAI Skydive. | 27.3k stars · created 15 Dec | 1 | 58 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 7 | [GitHub Sponsors took a $1k fee on a $1k donation](https://hyperknot.com/blog/github-sponsors-fee-bug/) | Discussions | Link to hyperknot.com | 3,114 pts · 897 comments | 1 | 57 | [Hacker News](https://news.ycombinator.com/best) |
| 8 | [HiDream Video: Advancing Physical and Causal Intelligence from…](https://huggingface.co/papers/2612.22396) | Papers | Video-generation intelligence depends not only on visual fidelity, but on faithful physical dynamics and… | 240 upvotes | 1 | 57 | [Hugging Face](https://huggingface.co/papers) |
| 9 | [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | Repositories | A Claude Code skill bundle for bug hunting and external red-team work - 87 skills, 17 slash commands, 681… | 39.3k stars · +31,430 this month | 1 | 56 | [GitHub trending](https://github.com/trending?since=monthly) |
| 10 | [The mental toll of working in tech](https://dev.to/klaudiagrz/the-mental-toll-of-working-in-tech-2m6k) | Posts | #mentalhealth, #discuss, #career | 169 reactions · 99 comments | 1 | 56 | [Dev.to](https://dev.to/top/month) |

<details>
<summary>Show 10 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 11 | [tiann/iDroid](https://github.com/tiann/iDroid) | Repositories | Open an app. You're in iOS. | 15.8k stars · created 9 Dec | 1 | 55 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 12 | [Levent Alpöge claims proof of the Generalized Riemann Hypothesis \[pdf\]](https://alpo.ge/remark.pdf) | Discussions | Link to alpo.ge | 2,935 pts · 2,128 comments | 1 | 54 | [Hacker News](https://news.ycombinator.com/best) |
| 13 | [Embodied-SafeWorld: A Comprehensive Benchmark for Human-Centric…](https://huggingface.co/papers/2612.21936) | Papers | As Embodied AI advances in perception, prediction, and control, safety evaluation becomes increasingly… | 193 upvotes | 1 | 54 | [Hugging Face](https://huggingface.co/papers) |
| 14 | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Repositories | The #1 agentic social search engine. | 85.5k stars · +17,109 this month | 1 | 53 | [GitHub trending](https://github.com/trending?since=monthly) |
| 15 | [skuza-oss/vodka](https://github.com/skuza-oss/vodka) | Repositories | VODKA — high-performance Windows D3D12 Xbox Series compatibility layer and desktop launcher by skuza. | 13.5k stars · created 6 Dec | 1 | 53 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 16 | [Is Coding with AI Actually Faster and Cheaper?](https://dev.to/sylwia-lask/is-coding-with-ai-actually-faster-and-cheaper-2810) | Posts | #ai, #programming, #productivity | 259 reactions · 258 comments | 1 | 52 | [Dev.to](https://dev.to/top/month) |
| 17 | [Nvidia Reinstates Jensen Huang as CEO](https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html) | Discussions | Link to cnbc.com | 2,871 pts · 3,837 comments | 1 | 51 | [Hacker News](https://news.ycombinator.com/best) |
| 18 | [Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429) | Papers | We present Vidu S3, a family of models for character interaction, video editing, and code-driven gaming. | 186 upvotes | 1 | 51 | [Hugging Face](https://huggingface.co/papers) |
| 19 | [rokartur/rscode](https://github.com/rokartur/rscode) | Repositories | Visual Studio Code, rebuilt in Rust | 13k stars · created 25 Nov | 1 | 50 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 20 | [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | Repositories | "CLI-Anything: Making ALL Software Agent-Native" -- CLI-Hub: https://clianything.cc/ | 74.5k stars · +15,649 this month | 1 | 49 | [GitHub trending](https://github.com/trending?since=monthly) |

</details>

<a id="week"></a>

## This week

Native week lists from GitHub, Hacker News, Dev.to and Hugging Face papers, scored together. Archive history in this window: 1 of 7 days. [Full week list →](windows/week.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | Repositories | Autonomous Hacking Agent for Red Team | 19.4k stars · +8,324 this week | 1 | 60 | [GitHub trending](https://github.com/trending?since=weekly) |
| 2 | [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | Repositories | The #1 open-source alternative to OpenAI Skydive. | 27.3k stars · created 15 Dec | 1 | 60 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 3 | [The end of Anna's Archive](https://annas-archive.gl/) | Discussions | Link to annas-archive.gl | 3,883 pts · 1,083 comments | 1 | 60 | [Hacker News](https://news.ycombinator.com/best) |
| 4 | [TypeScript Is Not Your Friend: The Illusion of Safety](https://dev.to/sylwia-lask/typescript-is-not-your-friend-the-illusion-of-safety-5d58) | Posts | #typescript, #javascript, #webdev | 211 reactions · 121 comments | 1 | 60 | [Dev.to](https://dev.to/top/week) |
| 5 | [360°-JEPA: Latent Prediction Is All You Need](https://huggingface.co/papers/2612.22573) | Papers | Can plain pretrained visual encoders master 360^circ panoramic geometry through latent prediction alone? | 273 upvotes | 1 | 60 | [Hugging Face](https://huggingface.co/papers) |
| 6 | [saadkamal/opensky](https://github.com/saadkamal/opensky) | Repositories | The best open-source alternative to OpenAI Skydive for macOS, Windows and Linux. | 5.1k stars · created 14 Dec | 1 | 58 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 7 | [lymvista/DeskDive](https://github.com/lymvista/DeskDive) | Repositories | Open-source ~17 MB Rust alternative to OpenAI Skydive for Linux, Windows & macOS. | 2.5k stars · created 15 Dec | 1 | 57 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 8 | [HiDream Video: Advancing Physical and Causal Intelligence from…](https://huggingface.co/papers/2612.22396) | Papers | Video-generation intelligence depends not only on visual fidelity, but on faithful physical dynamics and… | 240 upvotes | 1 | 57 | [Hugging Face](https://huggingface.co/papers) |
| 9 | [twobirdsfly/Hentai-Park](https://github.com/twobirdsfly/Hentai-Park) | Repositories | 跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源，支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 \| Cross-platform adult content client for… | 19.5k stars · +13,305 this week | 1 | 56 | [GitHub trending](https://github.com/trending?since=weekly) |
| 10 | [anomalyco/blood](https://github.com/anomalyco/blood) | Repositories | A safe systems programming language with zero unsafe, typed effects, value semantics, and a self-hosting… | 2.4k stars · created 12 Dec | 1 | 56 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |

<details>
<summary>Show 5 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 11 | [azakhary/humanoit](https://github.com/azakhary/humanoit) | Repositories | Open-source 3D character editor for body and face sculpting, strand-based hair grooming, garment design and… | 1.8k stars · created 15 Dec | 1 | 54 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 12 | [Researcher releases iOS zero-day after no response from Apple](https://github.com/lostfnm/hotd0g) | Discussions | Link to github.com | 2,510 pts · 1,279 comments | 1 | 54 | [Hacker News](https://news.ycombinator.com/best) |
| 13 | [ Year-End Book Exchange: Share the Books You Love!](https://dev.to/hemapriya_kanagala/year-end-book-exchange-share-the-books-you-love-c4d) | Posts | #discuss, #community, #watercooler | 132 reactions · 81 comments | 1 | 54 | [Dev.to](https://dev.to/top/week) |
| 14 | [Embodied-SafeWorld: A Comprehensive Benchmark for Human-Centric…](https://huggingface.co/papers/2612.21936) | Papers | As Embodied AI advances in perception, prediction, and control, safety evaluation becomes increasingly… | 193 upvotes | 1 | 54 | [Hugging Face](https://huggingface.co/papers) |
| 15 | [SirilLM/siri-llm](https://github.com/SirilLM/siri-llm) | Repositories | Siri 大模型：把 Siri 的通用问答和画图改成你自己的大模型 | 1.8k stars · created 16 Dec | 1 | 52 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |

</details>

<a id="year"></a>

## This year

Native year lists from GitHub, Hacker News, Dev.to and Hugging Face papers, scored together. Archive history in this window: 13 of 365 days. [Full year list →](windows/year.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Jia-Ethan/codex-keysmith](https://github.com/Jia-Ethan/codex-keysmith) | Repositories | Versioned Codex instruction deployment with preview, ownership manifests, hook isolation, scenario… | 4.8k stars · created 28 Jun | 1 | 60 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 2 | [Don't post generated/AI-edited comments. HN is for conversation…](https://news.ycombinator.com/newsguidelines.html#generated) | Discussions | Discussion thread on HN | 4,229 pts · 1,668 comments | 1 | 60 | [Hacker News](https://news.ycombinator.com/best) |
| 3 | [A New Chapter: DEV is Joining Forces with Major League Hacking (MLH)](https://dev.to/devteam/a-new-chapter-dev-is-joining-forces-with-major-league-hacking-mlh-3kfd) | Posts | #news, #devto, #hackathon | 455 reactions · 128 comments | 1 | 60 | [Dev.to](https://dev.to/top/year) |
| 4 | [llm-as-a-verifier/llm-as-a-verifier](https://github.com/llm-as-a-verifier/llm-as-a-verifier) | Repositories | LLM-as-a-Verifier is a general-purpose framework that provides fine-grained feedback for any agent without… | 3.4k stars · created 9 Apr | 1 | 58 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 5 | [Jensen Huang resigns](https://apnews.com/article/nvidia-megaspeed-china-singapore-huang-5403f152a601cf82ce939f1d24fffa0f) | Discussions | Link to apnews.com | 4,060 pts · 3,492 comments | 1 | 57 | [Hacker News](https://news.ycombinator.com/best) |
| 6 | [How to Become a Tech Conference Speaker (And Why You Might Regret It)](https://dev.to/sylwia-lask/how-to-become-a-tech-conference-speaker-and-why-you-might-regret-it-2ink) | Posts | #career, #speaking, #techtalks | 235 reactions · 120 comments | 1 | 56 | [Dev.to](https://dev.to/top/year) |
| 7 | [openlake-project/openlake](https://github.com/openlake-project/openlake) | Repositories | OpenLake is a high performance storage engine for efficient LLM inference and GPU Training | 3.1k stars · created 27 Apr | 1 | 55 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 8 | [The end of Anna's Archive](https://annas-archive.gl/) | Discussions | Link to annas-archive.gl | 3,883 pts · 1,083 comments | 1 | 54 | [Hacker News](https://news.ycombinator.com/best) |
| 9 | [qiuzhi2046/Qclaw](https://github.com/qiuzhi2046/Qclaw) | Repositories | 不用命令行，小白也能轻松玩转 OpenClaw | 2.8k stars · created 28 Mar | 1 | 53 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 10 | [DEV Wrapped 2026: A Little Year-End Surprise for Our Community ](https://dev.to/hemapriya_kanagala/dev-wrapped-2026-a-little-year-end-surprise-for-our-community-16la) | Posts | #discuss, #community, #showdev | 254 reactions · 120 comments | 1 | 52 | [Dev.to](https://dev.to/top/year) |

<details>
<summary>Show 5 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 11 | [Ghostty is leaving GitHub](https://mitchellh.com/writing/ghostty-leaving-github) | Discussions | Link to mitchellh.com | 3,521 pts · 1,051 comments | 1 | 51 | [Hacker News](https://news.ycombinator.com/best) |
| 12 | [1sdv/TripStar](https://github.com/1sdv/TripStar) | Repositories | TripStar 是一个创新的 AI… | 2.6k stars · created 7 Mar | 1 | 50 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 13 | [fayazara/Screendrop](https://github.com/fayazara/Screendrop) | Repositories | A beautiful screenshot + screen recording + Loom alternative - all native, self hostable and free. | 2.6k stars · created 26 Apr | 1 | 48 | [GitHub](https://docs.github.com/en/rest/search/search#search-repositories) |
| 14 | [Patrick Stewart has died](https://www.nytimes.com/2026/10/29/arts/television/patrick-stewart-dead.html) | Discussions | Link to nytimes.com | 3,314 pts · 769 comments | 1 | 48 | [Hacker News](https://news.ycombinator.com/best) |
| 15 | [We're Building AI to Replace Ourselves. What's the Plan?](https://dev.to/sylwia-lask/were-building-ai-to-replace-ourselves-whats-the-plan-4oll) | Posts | #discuss, #ai | 240 reactions · 220 comments | 1 | 48 | [Dev.to](https://dev.to/top/year) |

</details>

<a id="labs"></a>

## AI labs & big players

One row per lab. Click a lab for its announcements, models, SDK releases, incidents and leaderboard positions ([full page](labs/README.md)).

| Lab | Headlines + official posts | Latest | Newest model | Latest SDK release | Incidents 72 h | Best on LMArena text |
| --- | --- | --- | --- | --- | --- | --- |
| [Anthropic](labs/README.md#lab-anthropic) | 0 + 8 | [Disrupting a deceptive recruitment operation](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia) <sub>Anthropic · 16 Dec 17:34</sub> | [Anthropic: Claude Fable 5.2](https://openrouter.ai/anthropic/claude-fable-5.2) <sub>9 Nov 20:49</sub> | [v2.1.352](https://github.com/anthropics/claude-code/releases/tag/v2.1.352) <sub>claude-code · 17 Dec 19:35</sub> | 0 | #5 Claude Opus 5.5 (High) |
| [OpenAI](labs/README.md#lab-openai) | 8 + 4 | [Is ChatGPT Safe? What OpenAI Keeps and Who Can Read It](https://news.google.com/rss/articles/CBMiXEFVX3lxTE5xdldWdkFVaTd4VTgxSHhIbVNHYmtWcHlJTmdqRnFtREVoa0NaU0NpNHVNZDQ0Z3RWaWhKTG1qUlJ5MXp4blJQVHB0cFBkYTNxSk9IYUNXcTNDQkox?oc=5) <sub>Digital Boom · 18 Dec 07:22</sub> | [OpenAI: GPT-6.3 Astra](https://openrouter.ai/openai/gpt-6.3-astra) <sub>11 Dec 14:42</sub> | [0.180.0-alpha.5](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.5) <sub>codex · 18 Dec 05:24</sub> | **5** | #1 GPT-6.3 Astra (Max) |
| [Google DeepMind & Gemini](labs/README.md#lab-google) | 8 + 13 | [Google Pushed Gemini to Children Despite Internal Safety Warnings](https://news.google.com/rss/articles/CBMiugFBVV95cUxQRUlzZ256Z2dsT25IZE5SX1J4M1h3b3Zza1ozaGtZS3k3RFZNWHJOSVhhbEJHQWZJcFc0M1EycW5PRW52U1lXT3J2S3ZYS091d2xfR29kenhrVzRWMDJCVk9pTkVNU0VfdzI0TUJJLV9iRHRtTC1ZOFlFS2V0ZzRTV3VVLVdaTWMyWnNQc2d3TjFrYmdiaUhJeWlVOFM4MXFaaE9xTWRUZUpZNUs1TGtmZmFoYWlhMThvMmfSAb8BQVVfeXFMTmdkSXplY1RPXzlaUHhQNUdCUGVwODhSWThjb0ZtQllGU2ViUVltM1VZSG9WSjRUeHUtMTJkUmZOS3p5V2sxemZNSXN2SGJmaXFaZnUybEZXSWlyTzliQ1JDbHJKVGxlTFFtUkJhRVoyWTNOUGxTcU9YQzlOZVRmVzBYaDEzUFE4NVNPZUZHNGpsajdTdFlQYXJHMmp6bVhTTEV2SldkZkFvdm5zR05uU0RTQUJxM2NQaTV5ZUdoUjg?oc=5) <sub>Tasnim · 18 Dec 07:47</sub> | [google/gmr-v4](https://huggingface.co/google/gmr-v4) <sub>16 Dec 12:04</sub> | [Release…](https://github.com/google-gemini/gemini-cli/releases/tag/v0.76.0-nightly.20261218.gd2cc59adf) <sub>gemini-cli · 18 Dec 02:11</sub> | — | #2 Gemini 4 Carbon (High) |
| [Meta AI](labs/README.md#lab-meta) | 8 + 0 | [Diego Lopes’ Brief Run As No. 1 Lightweight Contender Ends After…](https://news.google.com/rss/articles/CBMixwFBVV95cUxNTDRNZWgwQTFYX1Qxc3l4LVVRVjRDZGVyeWwyU0t3cEtfUHFhY1RJcXo3clY0azJXQzVUZGE3YUJNVkR4dlI0UVhiaDRONFRaNG5qM0VnNXpMZkc4SHdNSFVyWlNTTFpTNWpCOVlIY0VkcXloWGFBN1d4VmFDOFg0VWdaWU5uaVE1NU84al9MSnBGNFlNaGgyaUI4NE14eTgzZ0dYcWZLaV8xZlI0ai1IN1ZublJfeDRCcWlRdFluQXkyNVkzWk1r?oc=5) <sub>NDTV Sports · 18 Dec 06:23</sub> | [facebook/MetaTextRecommender](https://huggingface.co/facebook/MetaTextRecommender) <sub>16 Dec 05:27</sub> | — | — | #9 Muse Wonder (Max) |
| [Microsoft AI](labs/README.md#lab-microsoft) | 8 + 0 | [Microsoft AI scanner finds a use-after-free flaw in Linux ksmbd](https://news.google.com/rss/articles/CBMitwFBVV95cUxPOGtoQjZ0eWIxMHZUeVpSODdXTUtOWEUyVDk0LTVtc0FReERkenBaUXZWSFFxdGplelVZZWNUNkJHQTFHVTVJQ3pyNFpZdkJkSFVNNE5kc0NNLUFreWtFSG1YWFNFbXlteExraVZWU2xnWEZUUUFTeXB1ZVlCcXRoNlV3cmlXVkVsTE5GVFBJRkUtRFlqdWpQUzRnOHRNNkJKeTROZlR3UURINTVQaG1JU0xzRDBBYzg?oc=5) <sub>MLQ.ai · 17 Dec 22:20</sub> | [microsoft/moge-2-vitb-normal](https://huggingface.co/microsoft/moge-2-vitb-normal) <sub>11 Dec 04:57</sub> | [python-1.48.0](https://github.com/microsoft/semantic-kernel/releases/tag/python-1.48.0) <sub>semantic-kernel · 8 Dec 16:20</sub> | — | — |
| [xAI](labs/README.md#lab-xai) | 8 + 0 | [Musk, SpaceX sued over claims Grok’s advice pushed a man into…](https://news.google.com/rss/articles/CBMitwFBVV95cUxPRExVb21ha1p4T0UyeU1vaFU5M1Y1a0t1NV8zT05SNnVzUDFqSEZxZUJWRE1rSE9pc0dYbGhxcGdvaVBBYVpXNUVaZDhheEVVcEFRYTNaSmY4UnVST25UN2FsM200LTdRWVp4NGFRVGFnS0J4U01zemk0QnBJTHJOQTFUQ0dfNTZhRjJMYjMya29TbTFacDdSVU9aUjJELXFrME5MTG1zTnhCODNydVNYT3JUYXNxbFU?oc=5) <sub>Cyprus Mail · 18 Dec 07:07</sub> | — | — | — | — |
| [Mistral AI](labs/README.md#lab-mistral) | 8 + 0 | [Mistral AI Unveils Nano and Flash 5 Models to Challenge China’s…](https://news.google.com/rss/articles/CBMiwAFBVV95cUxOam9pR2xjVk4yeEh0UmRZNTNVYTlJSUxJRF9VV0s5amxpSmxIQ0FPNzBWSHppUExtN0hqaUVwdTk2MzcyNElUWmEwNDlQbXZBVU5fSUZJUzRYNFd3LWJmb0VtZ0IxWl9vcXZFWGNnakxEUTdoUlI4dUVQOUE4SDlmTWhWMjh0T2Rndi0wamlTU2NscUYtT04teDMtUG5LQm5WVjNXZVdQNzlTVE9uX3JNWVZub0w1RHVkWEJNZVJiVU8?oc=5) <sub>CXO Digitalpulse · 18 Dec 07:30</sub> | [Mistral: Mistral 5 Flash](https://openrouter.ai/mistralai/mistral-5-flash) <sub>17 Dec 16:51</sub> | [python - v3.12.0…](https://github.com/mistralai/client-python/releases/tag/v3.12.0) <sub>client-python · 16 Dec 09:54</sub> | 0 | — |
| [Cohere](labs/README.md#lab-cohere) | 8 + 0 | [Cohere’s Parse 5.1 pitch: 1,000 pages for $1](https://news.google.com/rss/articles/CBMiQkFVX3lxTE1HaDZvdG84TXB2Q3MwUXd2MmFWZlh1QTVKVmZvV0J1MkF6VDhXeGptWDBwQkhRU1pZODlONmVQMzlUZw?oc=5) <sub>Digg · 17 Dec 15:34</sub> | [CohereLabs/North-Mini-Code-1.0-dspark](https://huggingface.co/CohereLabs/North-Mini-Code-1.0-dspark) <sub>10 Dec 23:09</sub> | [fern-generation-base--fernapi…](https://github.com/cohere-ai/cohere-python/releases/tag/fern-generation-base--fernapi--fern-python-sdk) <sub>cohere-python · 15 Dec 17:22</sub> | 0 | — |
| [NVIDIA](labs/README.md#lab-nvidia) | 8 + 5 | [Lutnick shifts blame over Nvidia AI chip sales in combative hearing](https://news.google.com/rss/articles/CBMiowFBVV95cUxQTzlvSUlSQXhEM3g4MGVGSjE2Nnh1dEk5LUN3aDZ0bThfblRJMlhKTnF4TFBvb3RMZ29lekdkSzRzMUZscjZxM25xT0JtaDh5QjVLLVFvYU1xMmtiRVRBQmk4QUZmMzFQTVQ0T0ZBMnNKTF9zMGNMbXRkS0NJYkJmeS12blVQNTdEcFRDNlVaMzlaZk1GSndJVWV3NTE1aFpIa0E0?oc=5) <sub>TMJ4 News · 18 Dec 07:36</sub> | [nvidia/Qwen4-35B-A3B-NVFP4](https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4) <sub>14 Dec 21:00</sub> | [v1.4.0rc7](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.4.0rc7) <sub>TensorRT-LLM · 15 Dec 07:42</sub> | — | — |
| [Amazon & AWS](labs/README.md#lab-amazon) | 8 + 5 | [Government of Uttar Pradesh and AWS sign MoU to advance AI and cloud…](https://news.google.com/rss/articles/CBMiwgFBVV95cUxOMmdhbEc4eHlxeGdCRXROdkx0dlpEY1h3S3pseVhrSUhYTW5CU0liczJ2Mml5WmR6TlVnamF1TkI5Wl9GUmRTY0lJcFNvWDN2Vk9QbVJYLUZnQzZvUGE3YzFoUHpnRHRaODZoVzd3bjZRel83VTJpTWE0WEc1alVqVHAyMXQyMGNPU2lHdXJ2NElTLXlKSjRyU25Sa0VVOE56ZXlHd25UZWRuS3dMTEo5UEhkMkFVX0JPLVdicDU0V1VKdw?oc=5) <sub>About Amazon India · 18 Dec 06:05</sub> | [amazon/ivus_ddpm_generation](https://huggingface.co/amazon/ivus_ddpm_generation) <sub>3 Dec 02:29</sub> | — | — | — |
| [Apple](labs/README.md#lab-apple) | 8 + 5 | [Settlement Deadlines Dec. 18–21: Apple $250M Closes Monday](https://news.google.com/rss/articles/CBMisgFBVV95cUxPU00zRVpCNWUweEFXMl90SzkzY3BiWGpsRkpvQk1ieTNKeXJ0d2RyXzVyaUZIOGlYU0RQVEM5RXlkaVZTbnUwdjhjSjZuQlR2ZGhFcGpqZFE2b3VhVVVaaWJpTVVjQ3loMXlGRTVybWdiM0J1T1BaRUdSY0Jzci1LSVdKdzFQb3Q2NzJLMWtPZmFEdldSZ2I0TGhfSTFoOHdLRGJkTGhzNjJJNFM5NV9FR213?oc=5) <sub>openclassactions.com · 18 Dec 06:48</sub> | [apple/FLiTo](https://huggingface.co/apple/FLiTo) <sub>14 Dec 21:22</sub> | [v0.33.0](https://github.com/ml-explore/mlx/releases/tag/v0.33.0) <sub>mlx · 18 Dec 06:59</sub> | — | — |
| [DeepSeek](labs/README.md#lab-deepseek) | 8 + 0 | [US commerce chief says trade team spared CXMT, DeepSeek from US curbs](https://news.google.com/rss/articles/CBMiwgFBVV95cUxNRjhqV1FDTjF2Sl9XdFRYaHY2WVpld3RnSE0ybkcwOU1UR1VuWVlIaHFJc0tYUFdmempoNmlzT291VFkzNFVXMElQNnI2WTdLa0VaaE9Oa2Rsc3dKbkgxZjlrLUxEMm5Ud3dZNG1NaGl0bDlLeDVhdTdiTzlzckhYTElmeDFvdGRPVWgwTjNGSlNKV1FMLThvYWhydC1pWE5OQ1AxWmxMSHdVY3BLMXN1S3FYaC1ad2dFTjhNSU9MRlRSQdIBwgFBVV95cUxOaGJfQk1OR2EzYlJwblNfV2RyMzNoQWNiUjBJbXZhMTBmWXlyV1Z1XzROX3AtbkQ5WVlvSXVZbzFuR0NpSmNYLVUyUWNySTZJa3hPU2ctVklRRWNnM0gtWmtXd01qS0h5djFHbG00ak44Ui00dnhja2NZZkIzb05PRkx2QUFxbW8wOUVBX0lEaDVDNHg4enJmN2lGZkp2M1p6UHZhOUxVRlFvdWQtNEhvbE5vVFdZMEdQcXRvOHFuVzNQUQ?oc=5) <sub>South China Morning Post · 18 Dec 07:00</sub> | [DeepSeek: DeepSeek V4.1 Flash 1214](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214) <sub>14 Dec 13:23</sub> | — | — | — |
| [Qwen & Alibaba](labs/README.md#lab-qwen) | 8 + 0 | [Mistral 5 is Europe’s Answer to DeepSeek, Qwen, and Kimi](https://news.google.com/rss/articles/CBMilgFBVV95cUxOYjhJa0FrOXZwbG1jVVNtcHk1WVpBa0Y2VnBrdkFxSmNmUmtDTklWbmlRUE9YUHhIWEVxVnV1ank2R3g0c2UwdHpScDN0NEtCSTBid3A2U0hBdHhaZ0Y0Y2h4VWdTeGxHT2xPa3lCNktMazk5MUhyREttRE1nQ1A2TzdraVIwSzRFVHZhWjEybW45bDNuRHc?oc=5) <sub>Analytics India Magazine · 18 Dec 06:30</sub> | [Qwen: Qwen4 35B A3B](https://openrouter.ai/qwen/qwen4-35b-a3b) <sub>4 Dec 03:21</sub> | [Release v0.30.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.6) <sub>qwen-code · 17 Dec 20:20</sub> | — | — |
| [Moonshot AI (Kimi)](labs/README.md#lab-moonshot) | 8 + 0 | [Mistral 5 is Europe’s Answer to DeepSeek, Qwen, and Kimi](https://news.google.com/rss/articles/CBMilgFBVV95cUxOYjhJa0FrOXZwbG1jVVNtcHk1WVpBa0Y2VnBrdkFxSmNmUmtDTklWbmlRUE9YUHhIWEVxVnV1ank2R3g0c2UwdHpScDN0NEtCSTBid3A2U0hBdHhaZ0Y0Y2h4VWdTeGxHT2xPa3lCNktMazk5MUhyREttRE1nQ1A2TzdraVIwSzRFVHZhWjEybW45bDNuRHc?oc=5) <sub>Analytics India Magazine · 18 Dec 06:30</sub> | [MoonshotAI: Kimi K3.1 Pro](https://openrouter.ai/moonshotai/kimi-k3.1-pro) <sub>23 Oct 19:56</sub> | — | — | — |
| [Zhipu (Z.ai, GLM)](labs/README.md#lab-zhipu) | 4 + 0 | [Mistral 5 vs GLM-5.5: GLM-5.4 Is the Real Comparison](https://news.google.com/rss/articles/CBMiYEFVX3lxTE41YXNmMTFjLURrYVFnblJWQk9KVHJiU3pNZzk5azl3ME1HUXJJUGthcXpNNC1pMGt5dXRUZHlMX29ud2xXU1NtRzd6TTdsUnFabXJ1OHphbEhRV1N1bWEzbQ?oc=5) <sub>OrcaRouter · 18 Dec 02:02</sub> | [Z.ai: GLM 5.4](https://openrouter.ai/z-ai/glm-5.4) <sub>2 Dec 05:47</sub> | — | — | — |
| [Perplexity](labs/README.md#lab-perplexity) | 2 + 0 | [Perplexity Launches AI Model For Developers: AI Coding Agent With…](https://news.google.com/rss/articles/CBMi7AFBVV95cUxOcVhEbk16SU5Yc29PUEkwLXo4V2lLNnhzd3NvV1Z0QWptamp5dWQ1V2h0V2RidnJDOURTdk93c25pallkcEFjV2J4X18xU0NRSVh5b0RJTWtOeHlEd00tb0xYbDhGNzJLVDd6T0ViakZhY0UzcE1FSDJYdXlIUHRhUzNtSmMtQnF0TzlXRVI1WnFxMmU5djZjNFRuTzVBZ1FiQlQ0azBYUTMzTzluSXBBSWhFYW9hWE43RFVxbTZPbzhObmx1SWtVc0E2SkV3YTR0emhmbTZTZnBuRm1PcUNEUDVlZTNFWVA1OV9TStIB8gFBVV95cUxQeEhmTnJ4dWEtTjl2SnZJbTZIaFZyV1ZYbFFUeUM0MHR6VTEza0luOURFV01HdXQ1SG5nLXBKQ3ktZGdGS3o0NlFXNmFVQ182UV9OYU14VmFFX2VzTmtNdEQwSXVzOWlUeWhZY2s5aV83QXFKWmFvQUVmMHhXejEtZEVsb3RleFNUNTRCeTJIWkN4MjhFYkJhQ012bnVDMlhYUFItSHhhOFFRNkJITzBxNktsaGljeHNHbTFMeTAyME9SVnY4VENiTHcteEJsUmY3NkpuNGtwZFBiMzItVTZteXRXd3hLaVRVNV9aOTNYdnJZUQ?oc=5) <sub>Free Press Journal · 18 Dec 04:48</sub> | — | — | 0 | — |
| [Hugging Face](labs/README.md#lab-huggingface) | 8 + 4 | [NVIDIA Plans to Retain Server Ownership and Share Revenue as It…](https://news.google.com/rss/articles/CBMiigFBVV95cUxPT0Nzd3ZaUHM2YmhIeURGZDB2NmZLVWpjVTVFRmc4NkFLRk9hcF9Ec3I5SXNSRkZFQXNnYllYbVlIOVIzUDJwWW1JempaTnZyYVhkWkdQN242SzFDVXhWTDFqVjJlMzRmaU1CWjJSa1lrdkpVWm40eVVpWm1wQVNTTHpFX3kyQVlmTVE?oc=5) <sub>www.tmgm.com · 18 Dec 06:12</sub> | — | [Patch release v5.27.1](https://github.com/huggingface/transformers/releases/tag/v5.27.1) <sub>transformers · 11 Dec 16:39</sub> | — | — |
| [Stability AI](labs/README.md#lab-stability) | 5 + 0 | [Stability AI Signature Models Blend Up to 14 Custom Models at Once](https://news.google.com/rss/articles/CBMihwFBVV95cUxQNFBRb2xabDdJajlyRTZrcDRqc196RFBzZFQ2YjVvTTFqaW9WZFlqLUp5emJMYWJUeUxOYWlqZDBDZUdCVDlXQlNiRWJxSHl3NlFTdXhERlJFd3lGZjVVVk12RGJvUkVUOWVmbzcyWWFkUVh0UmtEX3hfVTVQR2lGdEc5LXM3UUU?oc=5) <sub>Technobezz · 17 Dec 19:27</sub> | — | — | — | — |

<sub>Headlines: Google News search for the lab, last 48 h. Official posts: the lab's own blog or newsroom feed, last 14 days. Models: OpenRouter (60 days) and Hugging Face (30 days). SDK releases: GitHub releases feeds (14 days). Incidents: the lab's public status page. A dash means no source covers it.</sub>

<a id="media"></a>

## AI media: video, image, audio & voice

Video, image, music, speech and voice generation: provider headlines (Google News and outlet feeds, up to 2 per provider), LMArena text-to-video and text-to-image leaders, and trending open models on Hugging Face.

| # | Model or story | Provider | Modality | What's new | Date | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Google launches Nano Banana 3 for business developers](https://news.google.com/rss/articles/CBMiigFBVV95cUxPU1ZSZ1R0UUJySTBWMGtkU0pGUXpZcE12b2JQMk80dzEwWWFmdmVNUEJsZEF5Y3pIdFRHMlJ2VkY5S2o2QXlvVzdsTEVqcUMzb3EtZHE5OENqRThFVDdsQzNlVWRMRjdERGtzbmQ0ZVZLLTN4YTBDWmtKU09WczRuTmJzbU5kQ1BUYlE?oc=5) | Google Nano Banana | image | Headline · IT Brief Australia | 17 Dec 19:55 | [Google News](https://news.google.com/search?q=Udio+OR+HeyGen+OR+Synthesia+OR+%22Nano+Banana%22&hl=en-US&gl=US&ceid=US%3Aen) |
| 2 | [Google Nano Banana 3 Launches in Gemini: Explore New AI Image Creation and…](https://news.google.com/rss/articles/CBMickFVX3lxTE5jMVdGVy0ycHlKVDUyeTMzX1BKM2RzbjQ0ekxMQlhtWE5JUFZQSWNuRzlQTmlNZ2I4bUZQM0JhaXdQd1dUdmF2MC05STAtVkZRNnQySnJPdkI0aVpjSHUzb2REYUlWWW1rZVdvVFg4emxZUQ?oc=5) | Google Nano Banana | image | Headline · LiveChennai | 17 Dec 05:36 | [Google News](https://news.google.com/search?q=Udio+OR+HeyGen+OR+Synthesia+OR+%22Nano+Banana%22&hl=en-US&gl=US&ceid=US%3Aen) |
| 3 | [HeyGen Adds Face-Lock Verification to Block Unauthorized AI Avatars](https://news.google.com/rss/articles/CBMidkFVX3lxTE0tSzhXZ2dlQ3JHVUo3VVBSUVVuOVM5VmFZNS1CX2pvMEJyRGNQQUdnRS14SnN4MzQwa0h3MXZGYmxkYXBHQ1dYM2tqaW03b1FoUXVqd3ZWZXRDS2NGOXBfbkc1b1B1SGVHbmd4TlYzLVNpM0RxZnc?oc=5) | HeyGen | avatar video | Headline · BigGo Finance | 17 Dec 19:35 | [Google News](https://news.google.com/search?q=Udio+OR+HeyGen+OR+Synthesia+OR+%22Nano+Banana%22&hl=en-US&gl=US&ceid=US%3Aen) |
| 4 | [Synthesia vs HeyGen in 2026: Features, Pricing & Use Cases](https://news.google.com/rss/articles/CBMiWkFVX3lxTE5qUlhNTVFvWmM1NW0tSklnZ0t1TWF0U1FFM3VoajNmQVZ6dm5BSVpoSmZETUlBa3E3ZWtVUzVYUWlIaHdmclYxY05KeGdaNDYtWERKVGtuQXpoZw?oc=5) | HeyGen | avatar video | Headline · SSBCrack | 16 Dec 16:51 | [Google News](https://news.google.com/search?q=Udio+OR+HeyGen+OR+Synthesia+OR+%22Nano+Banana%22&hl=en-US&gl=US&ceid=US%3Aen) |
| 5 | [Stability AI Signature Models Blend Up to 14 Custom Models at Once](https://news.google.com/rss/articles/CBMihwFBVV95cUxQNFBRb2xabDdJajlyRTZrcDRqc196RFBzZFQ2YjVvTTFqaW9WZFlqLUp5emJMYWJUeUxOYWlqZDBDZUdCVDlXQlNiRWJxSHl3NlFTdXhERlJFd3lGZjVVVk12RGJvUkVUOWVmbzcyWWFkUVh0UmtEX3hfVTVQR2lGdEc5LXM3UUU?oc=5) | Stability AI | image, audio | Headline · Technobezz | 17 Dec 19:27 | [Google News](https://news.google.com/search?q=%22Stability+AI%22&hl=en-US&gl=US&ceid=US%3Aen) |
| 6 | [Stability AI Introduces Signature Models Beta for Custom Audio](https://news.google.com/rss/articles/CBMiW0FVX3lxTFBLWm1la0otMkpMUHA4N2M1eGo1ZFY3WFFZTXVxN3pzLXg4RXZ5enhZd3VXVjBuQjVSd3dCS1d3alRybFVqekNFQjlOb1BfamVWaHZkYTROTDRDUUE?oc=5) | Stability AI | image, audio | Headline · www.tokenpost.com | 17 Dec 08:48 | [Google News](https://news.google.com/search?q=%22Stability+AI%22&hl=en-US&gl=US&ceid=US%3Aen) |
| 7 | [NemoChonk Flash vs MiniMax M4: 40.4 vs a Measured 47](https://news.google.com/rss/articles/CBMihAFBVV95cUxPbnkwdDhHLWZQS0FBb2c2aGx5a3dmb3NsMWQwZ0lMYjJJdFhJRHFwQWxER0dxTVdEXzlYbTlmaXBjaWczTkQ3UWRGaWlTWGItRmVHWVlrVXZaa0YwRGwwTThfMGQyaEpUV256S2pHazhqZDZuSUdoRmdtSnFOcTdhWmZrRnE?oc=5) | MiniMax Hailuo | video | Headline · OrcaRouter | 17 Dec 18:47 | [Google News](https://news.google.com/search?q=Hailuo+OR+MiniMax+video+OR+Higgsfield+OR+Midjourney&hl=en-US&gl=US&ceid=US%3Aen) |
| 8 | [Mistral 5 Flash vs MiniMax M3.1 Flash: 40.4 vs 29 Explained](https://news.google.com/rss/articles/CBMid0FVX3lxTFB0ZzlpQkJOVU5YLVI0cG1kV2daNWZzcERVLURoeEVldVU4ZGR6WGc4a1NaMDJFMm5xd183SlVsZ29feV83MU50SnNadnBwbVoyVVRDX3FzNml1SmxMdF9MQjNuV1ZqSnlfRFl1MS0xV3hJQjhFZGNz?oc=5) | MiniMax Hailuo | video | Headline · OrcaRouter | 17 Dec 17:48 | [Google News](https://news.google.com/search?q=Hailuo+OR+MiniMax+video+OR+Higgsfield+OR+Midjourney&hl=en-US&gl=US&ceid=US%3Aen) |
| 9 | [Higgsfield Sells Google's AI Video for Less Than Google's List Price](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOVF9ibTRQR3JqZS1UY0gyM1RQb0hIRE5pQjlDMXJDVmJQdEhiQVFtal9uYzVrbmI1aWh4b3RaUkRuX3BzbDBSLTA5WWl6bkNvbUlDNmRnZm50b2ZOS0NQOHJHUDdRbEozV2Fld0d6b1dvTHJGU0pvXzdIa1JqLTFUaUtWMlJsNlFVbkVN?oc=5) | Higgsfield | video | Headline · Business Model Analyst | 17 Dec 18:00 | [Google News](https://news.google.com/search?q=Udio+OR+HeyGen+OR+Synthesia+OR+%22Nano+Banana%22&hl=en-US&gl=US&ceid=US%3Aen) |
| 10 | [How Higgsfield built a fast-growing business around AI video](https://news.google.com/rss/articles/CBMimwFBVV95cUxNa3A1OWlJT2M4TVl2Ri1KTFllZkphdlVFa2JzSEFOa2g5dmp4OXlrWkg1TnRMMUhrUUVBbDY5NFBsS3BueDZsOE9sSDM2aENkZjRNaFJrRW0xemRJUTgwdEF6cXZHRFIydlRyV2JFUjdWZGl1UGZDc2F5OEt1N1cxb3B4dkNnOF9TMHE0U3BMTUhTUEhIbnF6NFZOZw?oc=5) | Higgsfield | video | Headline · TechCrunch | 17 Dec 05:53 | [Google News](https://news.google.com/search?q=%22Luma+AI%22+OR+%22Pika%22+AI+video+OR+%22Kling%22+AI&hl=en-US&gl=US&ceid=US%3Aen) |

<details>
<summary>Show 20 more</summary>

| # | Model or story | Provider | Modality | What's new | Date | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 11 | [Black Forest Labs Acquires Mimic Robotics in Nine-Figure Deal, Creates…](https://news.google.com/rss/articles/CBMi0gFBVV95cUxPSVptbGxOTUFwSlVTUjQtTFdzQjM1RTZQUWYza2M5MkdjcmZweGRjdUFaV2hWUnBCWUY4XzVtazFtS2d4SjFPWU1IRE1vcE85NHk3LXhhQm5sMGZOX0piZGJLQjZNb3p4QU04cDBrNEVSS0tINGtpckREU1oza0szSWZzZWFtWmJnS0VkOWR1MXZIUzJhc0xCX0cxZ1JHQ1lGQVJZa1hxc0V6MnlXTm1FU0diRTBfZUxDSXRJdWFUSnVCMmJIcXNLc1RBVUxCYlUwRXc?oc=5) | Black Forest Labs (FLUX) | image | Headline · AI Insider | 17 Dec 11:57 | [Google News](https://news.google.com/search?q=%22Black+Forest+Labs%22+OR+FLUX+image+model+OR+ElevenLabs+OR+Suno&hl=en-US&gl=US&ceid=US%3Aen) |
| 12 | [Black Forest Labs buys robot maker Mimic](https://news.google.com/rss/articles/CBMidkFVX3lxTE9abHZzUHpVaHo2RHZla0sxTlVvYkxWT3ZzbVNnWE1RVThIZlNEZUR3XzdWa0FPVi1qdWNvVWQ1eGJWZGMwZDNsbUh0Z001ZXhIVWtJRE9vSUl4MTlfUkZMTW5ZUndfZlA4amh6VHQzekQ4RExHdGc?oc=5) | Black Forest Labs (FLUX) | image | Headline · IO+ | 15 Dec 20:20 | [Google News](https://news.google.com/search?q=%22Black+Forest+Labs%22+OR+FLUX+image+model+OR+ElevenLabs+OR+Suno&hl=en-US&gl=US&ceid=US%3Aen) |
| 13 | [Kuaishou’s Kling hits 45-second AI video, six days after Alibaba](https://news.google.com/rss/articles/CBMioAFBVV95cUxQaDdVclNKZy1oVnJUeTFCd0ZBcHNMTHktWmdqOWlkZEdPdUR2WVZLSkk4anRFc3Q4cDB1VmxlNHhsZUUyWE1Tc25JSFJmWk9CdS03UW5MZWtmOGR4QkgyUi01bzFzUHFwMmVobWRwTFJQYTZuRDA0a3dha2lhd1VWUEV0MlF6YWJFV3BYSzlFdjhEVzJ4UVhpX1dvelZGU2JH?oc=5) | Kling | video | Headline · TheStreet | 17 Dec 02:17 | [Google News](https://news.google.com/search?q=Sora+OpenAI+video+OR+%22Google+Veo%22+OR+%22Runway%22+AI+video&hl=en-US&gl=US&ceid=US%3Aen) |
| 14 | [Kling and the Cost of a Keeper](https://news.google.com/rss/articles/CBMiTkFVX3lxTFBDUjRvX1BtSTFBUnBkbkk3dk1fVFNhNm5qaEw1Z01xRlFCTVNLaDBMZGc3QzAtbzltWVRxOXBJRnZTNnlyR2Y2LXBvd3VtQQ?oc=5) | Kling | video | Headline · yespress.io | 15 Dec 21:35 | [Google News](https://news.google.com/search?q=%22Luma+AI%22+OR+%22Pika%22+AI+video+OR+%22Kling%22+AI&hl=en-US&gl=US&ceid=US%3Aen) |
| 15 | [Lyria 4 vs Udio 2: Pricing, API and the Missing Model](https://news.google.com/rss/articles/CBMiXEFVX3lxTE91Smtad2JsQjdWdTB6YjVWMUR5QlVjYUI3ek4yLW4waEhFdTM5UXk0bHo3azd0RFZya3ZrcXU3dDNDaVBWU3g3VHAyZjZNSmE3RDZQYTQzeVlCYU5Z?oc=5) | Udio | music | Headline · OrcaRouter | 16 Dec 07:37 | [Google News](https://news.google.com/search?q=Udio+OR+HeyGen+OR+Synthesia+OR+%22Nano+Banana%22&hl=en-US&gl=US&ceid=US%3Aen) |
| 16 | [I just discovered ChatGPT can make videos again — and you don’t need Sora](https://news.google.com/rss/articles/CBMiqwFBVV95cUxPQ0gwMWRwRHBqYUF2bHVUcFk5aDczYnoyeDVua0tuQ2o2aGtIUHJQeEZGNkRXaV8tcFlCOFZGMmtTdWg1OGVLSEtwX0hZdXZXTkIwc0FxUVVObVcxVGVFV2N1WU1kOG1OTlJKNDc4aG9TaW8tQ3puX3JpOFJwRk5Xbkt4bkRyVDFYWV9waEhTb0dYeEVjS0NHRGwyaEVqYXplZlR2T2ktb0l6a28?oc=5) | OpenAI Sora | video | Headline · Tom's Guide | 16 Dec 06:57 | [Google News](https://news.google.com/search?q=Sora+OpenAI+video+OR+%22Google+Veo%22+OR+%22Runway%22+AI+video&hl=en-US&gl=US&ceid=US%3Aen) |
| 17 | [Muse Video 2](https://lmarena.ai/leaderboard) | meta | video | #1 on LMArena text-to-video, rating 1595 (1,285 votes) | 2026-12-16 | [LMArena](https://lmarena.ai/leaderboard/text-to-video) |
| 18 | [Gemini Omni 1.2 Flash](https://lmarena.ai/leaderboard) | google | video | #2 on LMArena text-to-video, rating 1539 (57,301 votes) | 2026-12-16 | [LMArena](https://lmarena.ai/leaderboard/text-to-video) |
| 19 | [Gemini Omni 1.1 Flash](https://lmarena.ai/leaderboard) | google | video | #3 on LMArena text-to-video, rating 1513 (1,787 votes) | 2026-12-16 | [LMArena](https://lmarena.ai/leaderboard/text-to-video) |
| 20 | [Gemini Omni Flash](https://lmarena.ai/leaderboard) | google | video | #4 on LMArena text-to-video, rating 1511 (66,087 votes) | 2026-12-16 | [LMArena](https://lmarena.ai/leaderboard/text-to-video) |
| 21 | [kling-4.0-20261103](https://lmarena.ai/leaderboard) | kling | video | #5 on LMArena text-to-video, rating 1507 (1,353 votes) | 2026-12-16 | [LMArena](https://lmarena.ai/leaderboard/text-to-video) |
| 22 | [GPT-Image-2.5 Sunburst](https://lmarena.ai/leaderboard) | openai | image | #1 on LMArena text-to-image, rating 1428 (106,442 votes) | 2026-12-16 | [LMArena](https://lmarena.ai/leaderboard/text-to-image) |
| 23 | [GPT-Image-2.6 Sunburst (Medium)](https://lmarena.ai/leaderboard) | openai | image | #2 on LMArena text-to-image, rating 1415 (27,810 votes) | 2026-12-16 | [LMArena](https://lmarena.ai/leaderboard/text-to-image) |
| 24 | [GPT-Image-2.5 Flare](https://lmarena.ai/leaderboard) | openai | image | #3 on LMArena text-to-image, rating 1399 (105,176 votes) | 2026-12-16 | [LMArena](https://lmarena.ai/leaderboard/text-to-image) |
| 25 | [GPT-Image-2 (Medium)](https://lmarena.ai/leaderboard) | openai | image | #4 on LMArena text-to-image, rating 1380 (124,549 votes) | 2026-12-16 | [LMArena](https://lmarena.ai/leaderboard/text-to-image) |
| 26 | [MAI-Image-2.7](https://lmarena.ai/leaderboard) | microsoft-ai | image | #5 on LMArena text-to-image, rating 1378 (6,846 votes) | 2026-12-16 | [LMArena](https://lmarena.ai/leaderboard/text-to-image) |
| 27 | [Wan-AI/Wan2.2-TI2V-5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) | Wan-AI | video | Trending on Hugging Face (text-to-video) · 1,218 likes · apache-2.0 | created 18 Jul 11:35 | [Hugging Face](https://huggingface.co/models?sort=trending) |
| 28 | [Relic-Studios/DWD-UltraFrame](https://huggingface.co/Relic-Studios/DWD-UltraFrame) | Relic-Studios | video | Trending on Hugging Face (text-to-video) · 93 likes · agpl-3.0 | created 6 Dec 22:17 | [Hugging Face](https://huggingface.co/models?sort=trending) |
| 29 | [Roblox/mpeg-diffusion](https://huggingface.co/Roblox/mpeg-diffusion) | Roblox | video | Trending on Hugging Face (text-to-video) · 30 likes · apache-2.0 | created 9 Nov 23:50 | [Hugging Face](https://huggingface.co/models?sort=trending) |
| 30 | [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5) | Lightricks | video | Trending on Hugging Face (image-to-video) · 16,160 likes · other | created 23 Jul 09:55 | [Hugging Face](https://huggingface.co/models?sort=trending) |

</details>

<sub>[All AI media items by type](industries/ai-media.md)</sub>

<a id="map"></a>

## Industry map

One row per industry. **Top item** is its highest-scoring item today. An item can sit in more than one industry.

| Industry | Items | Top item | Strongest signal | Score | File |
| --- | --- | --- | --- | --- | --- |
| [AI & LLMs](#ind-ai-llms) | **567** <sub>65 sources</sub> | [openai/plugins](https://github.com/openai/plugins) | 11.6k stars · +1,248 today · +12.1% | 60 | [open](industries/ai-llms.md) |
| [AI agents & MCP](#ind-ai-agents) | **131** <sub>30 sources</sub> | [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) | 6.2k stars · +265 today · +4.5% | 60 | [open](industries/ai-agents.md) |
| [AI media: video, image, audio & voice](#ind-ai-media) | **90** <sub>8 sources</sub> | [ACE-Music/ACE-Music-V1-Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash) | 1,104 likes · 9k dl/30d | 48 | [open](industries/ai-media.md) |
| [Developer tools](#ind-devtools) | **168** <sub>23 sources</sub> | [openai/plugins](https://github.com/openai/plugins) | 11.6k stars · +1,248 today · +12.1% | 60 | [open](industries/devtools.md) |
| [Cloud & DevOps](#ind-cloud-devops) | **80** <sub>25 sources</sub> | [clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev) | 165.6k stars · +322 today · +0.2% | 60 | [open](industries/cloud-devops.md) |
| [Cybersecurity](#ind-cybersecurity) | **101** <sub>33 sources</sub> | [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | 248 pts · 38 comments · 24 pts/h | 73 | [open](industries/cybersecurity.md) |
| [Data & analytics](#ind-data-analytics) | **31** <sub>13 sources</sub> | [Vyber07/cyber-security](https://huggingface.co/datasets/Vyber07/cyber-security) | 3,576 likes · 166.4k dl/30d | 60 | [open](industries/data-analytics.md) |
| [Web & frontend](#ind-web-frontend) | **41** <sub>10 sources</sub> | [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | 248 pts · 38 comments · 24 pts/h | 73 | [open](industries/web-frontend.md) |
| [Mobile](#ind-mobile) | **27** <sub>15 sources</sub> | [Own Your Phone](https://www.ownyourphone.org/) | 1,789 pts · 512 comments · 51 pts/h | 70 | [open](industries/mobile.md) |
| [Markets & economy](#ind-markets-economy) | **150** <sub>28 sources</sub> | [degenview/degenview](https://github.com/degenview/degenview) | 482 stars · +28 today · +6.2% | 54 | [open](industries/markets-economy.md) |
| [Fintech & payments](#ind-fintech) | **65** <sub>23 sources</sub> | [degenview/degenview](https://github.com/degenview/degenview) | 482 stars · +28 today · +6.2% | 54 | [open](industries/fintech.md) |
| [Crypto & web3](#ind-crypto-web3) | **45** <sub>12 sources</sub> | [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | 248 pts · 38 comments · 24 pts/h | 73 | [open](industries/crypto-web3.md) |
| [Health & biotech](#ind-health-biotech) | **47** <sub>12 sources</sub> | [heise3/ExtremaRank](https://github.com/heise3/ExtremaRank) | 264 stars · created 3 Oct | 48 | [open](industries/health-biotech.md) |
| [Robotics & hardware](#ind-robotics-hardware) | **48** <sub>22 sources</sub> | [Own Your Phone](https://www.ownyourphone.org/) | 1,789 pts · 512 comments · 51 pts/h | 70 | [open](industries/robotics-hardware.md) |
| [Semiconductors & chips](#ind-semiconductors) | **67** <sub>24 sources</sub> | [Tell HN: Opus5.5 safeguards trigger when asking about…](https://news.ycombinator.com/item?id=50933107) | 730 pts · 335 comments · 34 pts/h | 60 | [open](industries/semiconductors.md) |
| [Climate & energy](#ind-climate-energy) | **33** <sub>13 sources</sub> | [AFPA: Alternating FBSDE--PINN Algorithm for…](https://arxiv.org/abs/2612.29093) | q-fin.CP · new | 15 | [open](industries/climate-energy.md) |
| [E-commerce & retail](#ind-ecommerce-retail) | **40** <sub>19 sources</sub> | [Conic Reformulations and Lagrangian Decomposition for…](https://arxiv.org/abs/2612.28446) | math.OC · new | 15 | [open](industries/ecommerce-retail.md) |
| [Gaming & XR](#ind-gaming-xr) | **26** <sub>9 sources</sub> | [horizon-rust/horizon](https://github.com/horizon-rust/horizon) | 15.2k stars · +539 today · +3.7% | 24 | [open](industries/gaming-xr.md) |
| [Enterprise SaaS & productivity](#ind-enterprise-saas) | **14** <sub>9 sources</sub> | [Vyber07/cyber-security](https://huggingface.co/datasets/Vyber07/cyber-security) | 3,576 likes · 166.4k dl/30d | 60 | [open](industries/enterprise-saas.md) |
| [Education](#ind-education) | **18** <sub>8 sources</sub> | [talharaziq/Advanced-Bioinformatics](https://github.com/talharaziq/Advanced-Bioinformatics) | 102 stars · created 21 Oct | 34 | [open](industries/education.md) |
| [Media & creator economy](#ind-media-creator) | **55** <sub>27 sources</sub> | [ai](https://www.npmjs.com/package/ai) | 51.4M dl/week | 54 | [open](industries/media-creator.md) |
| [Space & mobility](#ind-space-mobility) | **37** <sub>9 sources</sub> | [Tesla Cybercab crash in Texas comes amid robotaxi…](https://techcrunch.com/2026/12/17/tesla-cybercab-crash-in-texas-comes-amid-robotaxi-expansion/) | TechCrunch · 17 Dec 23:55 | 28 | [open](industries/space-mobility.md) |
| [Policy & regulation](#ind-policy-regulation) | **74** <sub>37 sources</sub> | [Own Your Phone](https://www.ownyourphone.org/) | 1,789 pts · 512 comments · 51 pts/h | 70 | [open](industries/policy-regulation.md) |
| [Other](#ind-other) | **104** <sub>14 sources</sub> | [Internet Friends](https://xkcd.com/3338/) | 2,468 pts · 509 comments · 69 pts/h | 73 | [open](industries/other.md) |

<a id="industries"></a>

## Industries

Top 3 per industry, highest score first (more behind "Show more"). The same columns in every industry.

<a id="ind-ai-llms"></a>

### AI & LLMs

Foundation models, inference, ML research and the labs behind them. **567 items** · [full list →](industries/ai-llms.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [openai/plugins](https://github.com/openai/plugins) | Repositories | OpenAI Plugins | 11.6k stars · +1,248 today | 1 | 60 | [GitHub trending](https://github.com/trending?since=daily) |
| 2 | [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) | Repositories | Skills for the Gemini API, SDK and model/agent interactions | 6.2k stars · +265 today | 1 | 60 | [GitHub trending](https://github.com/trending?since=daily) |
| 3 | [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | Models | image-text-to-text · transformers | 3,671 likes · 66.8k dl/30d | 1 | 60 | [Hugging Face](https://huggingface.co/models?sort=trending) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [harness-hub/harness-leaderboard](https://huggingface.co/spaces/harness-hub/harness-leaderboard) | Demos (Spaces) | Which coding-agent harness should you use for your model? | 899 likes | 1 | 60 | [Hugging Face](https://huggingface.co/spaces?sort=trending) |
| 5 | [Vyber07/cyber-security](https://huggingface.co/datasets/Vyber07/cyber-security) | Datasets | Cybersecurity AI Knowledge Base — PhD-Level Dataset Overview This is the most… | 3,576 likes · 166.4k dl/30d | 1 | 60 | [Hugging Face](https://huggingface.co/datasets?sort=trending) |
| 6 | [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Models | image-text-to-text · transformers | 10,489 likes · 378.6k dl/30d | 1 | 56 | [Hugging Face](https://huggingface.co/models?sort=trending) |
| 7 | [hugging-apps/bfs-best-face-swap](https://huggingface.co/spaces/hugging-apps/bfs-best-face-swap) | Demos (Spaces) | Head swap with the BFS LoRA on Qwen-Image-2.1 (+turbo) | 1,410 likes | 1 | 55 | [Hugging Face](https://huggingface.co/spaces?sort=trending) |
| 8 | [google/physical-engineerings-last-exam](https://huggingface.co/datasets/google/physical-engineerings-last-exam) | Datasets | Physical-Engineering’s Last Exam (Dev Set) Physical-Engineering’s Last Exam (PLE) is a… | 858 likes · 1M dl/30d | 1 | 55 | [Hugging Face](https://huggingface.co/datasets?sort=trending) |
| 9 | [COOK-E: Beyond Solo Tasks, Towards Human-Robot Collaboration in…](https://huggingface.co/papers/2612.27404) | Papers | Are current embodied policies ready to collaborate with real humans? | 36 upvotes | 1 | 55 | [Hugging Face](https://huggingface.co/papers) |
| 10 | [ai](https://www.npmjs.com/package/ai) | Packages | The TypeScript AI library by Vercel. | 51.4M dl/week | 1 | 54 | [npm](https://www.npmjs.com/) |

</details>

<sub>557 more in [AI & LLMs](industries/ai-llms.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-ai-agents"></a>

### AI agents & MCP

Agent frameworks, skills, tool use and Model Context Protocol servers. **131 items** · [full list →](industries/ai-agents.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) | Repositories | Skills for the Gemini API, SDK and model/agent interactions | 6.2k stars · +265 today | 1 | 60 | [GitHub trending](https://github.com/trending?since=daily) |
| 2 | [harness-hub/harness-leaderboard](https://huggingface.co/spaces/harness-hub/harness-leaderboard) | Demos (Spaces) | Which coding-agent harness should you use for your model? | 899 likes | 1 | 60 | [Hugging Face](https://huggingface.co/spaces?sort=trending) |
| 3 | [@modelcontextprotocol/sdk](https://www.npmjs.com/package/@modelcontextprotocol/sdk) | Packages | Model Context Protocol implementation for TypeScript | 103.3M dl/week | 1 | 60 | [npm](https://www.npmjs.com/) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [@modelcontextprotocol/core](https://www.npmjs.com/package/@modelcontextprotocol/core) | Packages | Model Context Protocol for TypeScript — public Zod schemas (spec + OAuth/OpenID) | 53.6M dl/week | 1 | 57 | [npm](https://www.npmjs.com/) |
| 5 | [mattpocock/skills](https://github.com/mattpocock/skills) | Repositories | Skills for Real Engineers. | 351.2k stars · +1,347 today | 1 | 55 | [GitHub trending](https://github.com/trending?since=daily) |
| 6 | [ai](https://www.npmjs.com/package/ai) | Packages | The TypeScript AI library by Vercel. | 51.4M dl/week | 1 | 54 | [npm](https://www.npmjs.com/) |
| 7 | [harness-hub/UltraTerminal](https://huggingface.co/datasets/harness-hub/UltraTerminal) | Datasets | UltraTerminal UltraTerminal is an inventory of 4,923 runnable agent tasks for… | 713 likes · 42.9k dl/30d | 1 | 50 | [Hugging Face](https://huggingface.co/datasets?sort=trending) |
| 8 | [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | Repositories | from vibe coding to agentic engineering - practice makes claude perfect | 72.8k stars · +1,265 today | 1 | 49 | [GitHub trending](https://github.com/trending?since=daily) |
| 9 | [yikart/AiToEarn](https://github.com/yikart/AiToEarn) | Repositories | Let's use AI to Earn! | 30.1k stars · +321 today | 1 | 48 | [GitHub trending](https://github.com/trending/typescript?since=daily) |
| 10 | [t8y2/dbx](https://github.com/t8y2/dbx) | Repositories | lightweight cross-platform database client for 100+ databases, including MySQL, PostgreSQL, SQLite, Redis… | 33.9k stars · +225 today | 1 | 48 | [GitHub trending](https://github.com/trending/rust?since=daily) |

</details>

<sub>121 more in [AI agents & MCP](industries/ai-agents.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-ai-media"></a>

### AI media: video, image, audio & voice

Generative video, image, music, speech and voice models and the companies that make them. **90 items** · [full list →](industries/ai-media.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [ACE-Music/ACE-Music-V1-Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash) | Models | text-to-audio · ace-music | 1,104 likes · 9k dl/30d | 1 | 48 | [Hugging Face](https://huggingface.co/models?sort=trending) |
| 2 | [MiniMaxAI/minimax-h3-image](https://huggingface.co/spaces/MiniMaxAI/minimax-h3-image) | Demos (Spaces) | Text-to-image and multi-image editing in 6 steps | 679 likes | 1 | 45 | [Hugging Face](https://huggingface.co/spaces?sort=trending) |
| 3 | [RPGForgeAI/librivox-character-voices](https://huggingface.co/datasets/RPGForgeAI/librivox-character-voices) | Datasets | LibriVox Character Voices 3,713 voices, ready to clone. | 556 likes · 15.9k dl/30d | 1 | 40 | [Hugging Face](https://huggingface.co/datasets?sort=trending) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Repositories | Open-source AI video editor: edit your own footage, or create and remake any video with Claude Code, Codex… | 109.8k stars · +1,463 today | 1 | 30 | [GitHub trending](https://github.com/trending/typescript?since=daily) |
| 5 | [Google gives music its own Nano Banana](https://news.google.com/rss/articles/CBMifkFVX3lxTE9mVHhJN1ZrbTk1dm5oZHByUzVjdkVFWWEwVGM1VnpYNnlZdnhhLXFEYXBVcmJIOHoyRmtIcFYwUE1mQ1UwMTVVUy0xVm9INlVMUlNQeGpVVkt4blVoOHhKSXd5aHN6Um8wdDRVRXV1YWN0QU9JbUNpWURSa0w1Zw?oc=5) | Headlines | Headline via Google News (The Rundown AI) | The Rundown AI · 16 Dec 14:01 | **2** <sub>Google News, The Rundown AI</sub> | 28 | [Google News](https://news.google.com/search?q=Udio+OR+HeyGen+OR+Synthesia+OR+%22Nano+Banana%22&hl=en-US&gl=US&ceid=US%3Aen) |
| 6 | [ideogram-ai/Ideogram-4.6-dev-Comfy](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy) | Models | image-to-image · diffusion-single-file | 1,267 likes · 431.8k dl/30d | 1 | 28 | [Hugging Face](https://huggingface.co/models?sort=trending) |
| 7 | [ideogram-ai/ideogram-4.6](https://huggingface.co/spaces/ideogram-ai/ideogram-4.6) | Demos (Spaces) | Ideogram 4.6 text-to-image and iterative editing | 108 likes | 1 | 25 | [Hugging Face](https://huggingface.co/spaces?sort=trending) |
| 8 | [ideogram-ai/Ideogram-4.6-dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev) | Models | image-to-image · diffusers | 1,365 likes · 9.2k dl/30d | 1 | 24 | [Hugging Face](https://huggingface.co/models?sort=trending) |
| 9 | [Wan-Video/Wan2.1](https://github.com/Wan-Video/Wan2.1) | Repositories | Wan: Open and Advanced Large-Scale Video Generative Models | 17.7k stars · +51 today | 1 | 20 | [GitHub trending](https://github.com/trending/python?since=daily) |
| 10 | [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5) | Models | image-to-video · diffusion-single-file | 16,160 likes · 3.4M dl/30d | 1 | 16 | [Hugging Face](https://huggingface.co/models?sort=trending) |

</details>

<sub>80 more in [AI media: video, image, audio & voice](industries/ai-media.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-devtools"></a>

### Developer tools

Languages, editors, CLIs, package ecosystems and the software toolchain. **168 items** · [full list →](industries/devtools.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [openai/plugins](https://github.com/openai/plugins) | Repositories | OpenAI Plugins | 11.6k stars · +1,248 today | 1 | 60 | [GitHub trending](https://github.com/trending?since=daily) |
| 2 | [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) | Repositories | Skills for the Gemini API, SDK and model/agent interactions | 6.2k stars · +265 today | 1 | 60 | [GitHub trending](https://github.com/trending?since=daily) |
| 3 | [danieldaeschle/rusty-teams](https://github.com/danieldaeschle/rusty-teams) | Repositories | A fast, native Microsoft Teams chat client. | 3.1k stars · +670 today | 1 | 60 | [GitHub trending](https://github.com/trending?since=daily) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [gofiber/fiber](https://github.com/gofiber/fiber) | Repositories |  Express inspired web framework written in Go | 41k stars · +385 today | 1 | 60 | [GitHub trending](https://github.com/trending?since=daily) |
| 5 | [@modelcontextprotocol/sdk](https://www.npmjs.com/package/@modelcontextprotocol/sdk) | Packages | Model Context Protocol implementation for TypeScript | 103.3M dl/week | 1 | 60 | [npm](https://www.npmjs.com/) |
| 6 | [@modelcontextprotocol/core](https://www.npmjs.com/package/@modelcontextprotocol/core) | Packages | Model Context Protocol for TypeScript — public Zod schemas (spec + OAuth/OpenID) | 53.6M dl/week | 1 | 57 | [npm](https://www.npmjs.com/) |
| 7 | [Former VirtualBox Developers Looking At Creating A Fork](https://www.phoronix.com/news/VirtualBox-Fork-Likely) | Posts | #linux, #virtualization | 39 score · 8 comments | 1 | 56 | [Lobsters](https://lobste.rs/) |
| 8 | [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | Repositories | Find vulnerabilities, misconfigurations, secrets, SBOM in containers, Kubernetes, code repositories, clouds… | 40.9k stars · +369 today | 1 | 54 | [GitHub trending](https://github.com/trending?since=daily) |
| 9 | [mermaid-js/mermaid](https://github.com/mermaid-js/mermaid) | Repositories | Generation of diagrams like flowcharts or sequence diagrams from text in a similar manner as markdown | 91.6k stars · +43 today | 1 | 54 | [GitHub trending](https://github.com/trending/typescript?since=daily) |
| 10 | [degenview/degenview](https://github.com/degenview/degenview) | Repositories | Open-source TradingView alternative with Pine script support | 482 stars · +28 today | 1 | 54 | [GitHub trending](https://github.com/trending/rust?since=daily) |

</details>

<sub>158 more in [Developer tools](industries/devtools.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-cloud-devops"></a>

### Cloud & DevOps

Infrastructure, containers, CI/CD, self-hosting, outages and operations. **80 items** · [full list →](industries/cloud-devops.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev) | Repositories | A modern GUI client based on Tauri, designed to run in Windows, macOS and Linux for tailored proxy experience | 165.6k stars · +322 today | 1 | 60 | [GitHub trending](https://github.com/trending/typescript?since=daily) |
| 2 | [Former VirtualBox Developers Looking At Creating A Fork](https://www.phoronix.com/news/VirtualBox-Fork-Likely) | Posts | #linux, #virtualization | 39 score · 8 comments | 1 | 56 | [Lobsters](https://lobste.rs/) |
| 3 | [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | Repositories | Find vulnerabilities, misconfigurations, secrets, SBOM in containers, Kubernetes, code repositories, clouds… | 40.9k stars · +369 today | 1 | 54 | [GitHub trending](https://github.com/trending?since=daily) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [@ai-sdk/gateway](https://www.npmjs.com/package/@ai-sdk/gateway) | Packages | Vercel AI Gateway provider for the AI SDK — call 100+ models from OpenAI, Anthropic, Google, and more with… | 50.1M dl/week | 1 | 51 | [npm](https://www.npmjs.com/) |
| 5 | [LosaLosSantos/aurelio-finance](https://github.com/LosaLosSantos/aurelio-finance) | Repositories | Open-source personal finance app with an AI financial advisor: track your net worth, investments, ETFs, cash… | 331 stars · created 6 Oct | 1 | 50 | [GitHub](https://github.com/topics/fintech) |
| 6 | [t8y2/dbx](https://github.com/t8y2/dbx) | Repositories | lightweight cross-platform database client for 100+ databases, including MySQL, PostgreSQL, SQLite, Redis… | 33.9k stars · +225 today | 1 | 48 | [GitHub trending](https://github.com/trending/rust?since=daily) |
| 7 | [morluto/rea](https://github.com/morluto/rea) | Repositories | Reverse engineer anything, Reimagine everything. | 503.2k stars · +1,215 today | 1 | 42 | [GitHub trending](https://github.com/trending/typescript?since=daily) |
| 8 | [skyhook-io/radar](https://github.com/skyhook-io/radar) | Repositories | The missing open-source Kubernetes UI with a built-in MCP server for AI agents. | 4.5k stars · +17 today | 1 | 42 | [GitHub trending](https://github.com/trending/go?since=daily) |
| 9 | [ardia-browser/ardia](https://github.com/ardia-browser/ardia) | Repositories | Free, open-source Chromium browser with Arc's sidebar, Dia's polish, uBlock Origin, and a CLI for your own… | 4.7k stars · +143 today | 1 | 36 | [GitHub trending](https://github.com/trending/rust?since=daily) |
| 10 | [vxcontrol/pentagi](https://github.com/vxcontrol/pentagi) | Repositories | Fully autonomous AI Agents system capable of performing complex penetration testing tasks | 36.5k stars · +96 today | 1 | 36 | [GitHub trending](https://github.com/trending/go?since=daily) |

</details>

<sub>70 more in [Cloud & DevOps](industries/cloud-devops.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-cybersecurity"></a>

### Cybersecurity

Exploited and new vulnerabilities, attacks, defence and security tooling. **101 items** · [full list →](industries/cybersecurity.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | Discussions | Link to blog.magnolia-ca.eu | 248 pts · 38 comments | **2** <sub>Hacker News, Lobsters</sub> | 73 | [Hacker News](https://news.ycombinator.com/) |
| 2 | [Own Your Phone](https://www.ownyourphone.org/) | Discussions | Link to ownyourphone.org | 1,789 pts · 512 comments | **2** <sub>Hacker News, Lobsters</sub> | 70 | [Hacker News](https://news.ycombinator.com/) |
| 3 | [Vyber07/cyber-security](https://huggingface.co/datasets/Vyber07/cyber-security) | Datasets | Cybersecurity AI Knowledge Base — PhD-Level Dataset Overview This is the most… | 3,576 likes · 166.4k dl/30d | 1 | 60 | [Hugging Face](https://huggingface.co/datasets?sort=trending) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | Repositories | Find vulnerabilities, misconfigurations, secrets, SBOM in containers, Kubernetes, code repositories, clouds… | 40.9k stars · +369 today | 1 | 54 | [GitHub trending](https://github.com/trending?since=daily) |
| 5 | [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | Repositories | Autonomous Hacking Agent for Red Team | 19.4k stars · +1,419 today | 1 | 47 | [GitHub trending](https://github.com/trending?since=daily) |
| 6 | [Ask HN: Anyone nervous we'll see an explosion in cyber attacks over…](https://news.ycombinator.com/item?id=50933620) | Discussions | Discussion thread on HN | 202 pts · 263 comments | 1 | 45 | [Hacker News](https://news.ycombinator.com/ask) |
| 7 | [Advancing frontier cyber defense with Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | Headlines | Gemini Titanium logo on a metallic blue background | Google AI blog · 16 Dec 17:00 | **3** <sub>Google AI blog, Google DeepMind blog, Google</sub> | 42 | [Google AI blog](https://blog.google/technology/ai/rss/) |
| 8 | [morluto/rea](https://github.com/morluto/rea) | Repositories | Reverse engineer anything, Reimagine everything. | 503.2k stars · +1,215 today | 1 | 42 | [GitHub trending](https://github.com/trending/typescript?since=daily) |
| 9 | [vxcontrol/pentagi](https://github.com/vxcontrol/pentagi) | Repositories | Fully autonomous AI Agents system capable of performing complex penetration testing tasks | 36.5k stars · +96 today | 1 | 36 | [GitHub trending](https://github.com/trending/go?since=daily) |
| 10 | [CVE-2026-151754](https://nvd.nist.gov/vuln/detail/CVE-2026-151754) | Vulnerabilities | Barracuda Email Security Gateway OS Command Injection Vulnerability | CVSS not scored · exploited | **2** <sub>CISA KEV, NVD</sub> | 28 | [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) |

</details>

<sub>91 more in [Cybersecurity](industries/cybersecurity.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-data-analytics"></a>

### Data & analytics

Databases, datasets, pipelines, analytics and BI. **31 items** · [full list →](industries/data-analytics.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Vyber07/cyber-security](https://huggingface.co/datasets/Vyber07/cyber-security) | Datasets | Cybersecurity AI Knowledge Base — PhD-Level Dataset Overview This is the most… | 3,576 likes · 166.4k dl/30d | 1 | 60 | [Hugging Face](https://huggingface.co/datasets?sort=trending) |
| 2 | [google/physical-engineerings-last-exam](https://huggingface.co/datasets/google/physical-engineerings-last-exam) | Datasets | Physical-Engineering’s Last Exam (Dev Set) Physical-Engineering’s Last Exam (PLE) is a… | 858 likes · 1M dl/30d | 1 | 55 | [Hugging Face](https://huggingface.co/datasets?sort=trending) |
| 3 | [harness-hub/UltraTerminal](https://huggingface.co/datasets/harness-hub/UltraTerminal) | Datasets | UltraTerminal UltraTerminal is an inventory of 4,923 runnable agent tasks for… | 713 likes · 42.9k dl/30d | 1 | 50 | [Hugging Face](https://huggingface.co/datasets?sort=trending) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [t8y2/dbx](https://github.com/t8y2/dbx) | Repositories | lightweight cross-platform database client for 100+ databases, including MySQL, PostgreSQL, SQLite, Redis… | 33.9k stars · +225 today | 1 | 48 | [GitHub trending](https://github.com/trending/rust?since=daily) |
| 5 | [r3nzsec/air-ds-2026-001-artex-mizan-chain](https://huggingface.co/datasets/r3nzsec/air-ds-2026-001-artex-mizan-chain) | Datasets | AIR-DS-2026-001: ARTEX vs Mizan Chain Evidence from one night in which an autonomous AI… | 497 likes · 10.6k dl/30d | 1 | 45 | [Hugging Face](https://huggingface.co/datasets?sort=trending) |
| 6 | [RPGForgeAI/librivox-character-voices](https://huggingface.co/datasets/RPGForgeAI/librivox-character-voices) | Datasets | LibriVox Character Voices 3,713 voices, ready to clone. | 556 likes · 15.9k dl/30d | 1 | 40 | [Hugging Face](https://huggingface.co/datasets?sort=trending) |
| 7 | [DSFFGFG456/fable-5-coding-and-debugging-traces](https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces) | Datasets | Claude Fable 5 Agent Traces 2,380 TRAJECTORIES · 12,490 TRAINING ROWS · 14 MB PARQUET ·… | 193 likes · 4.6k dl/30d | 1 | 35 | [Hugging Face](https://huggingface.co/datasets?sort=trending) |
| 8 | [talharaziq/Advanced-Bioinformatics](https://github.com/talharaziq/Advanced-Bioinformatics) | Repositories | A free, hands-on bioinformatics roadmap from Linux, Python & R to RNA-seq, genomics, Bioconductor, and… | 102 stars · created 21 Oct | 1 | 34 | [GitHub](https://github.com/topics/bioinformatics) |
| 9 | [seaweedfs/seaweedfs](https://github.com/seaweedfs/seaweedfs) | Repositories | SeaweedFS is a distributed storage system for object storage (S3), file systems, Iceberg table buckets, and… | 36.6k stars · +18 today | 1 | 30 | [GitHub trending](https://github.com/trending/go?since=daily) |
| 10 | [commoncrawl/atlantic-cc-v1.0](https://huggingface.co/datasets/commoncrawl/atlantic-cc-v1.0) | Datasets | Atlantic-CC v1.0 Atlantic-CC is a 17.1T-token open pretraining dataset built from Common… | 599 likes · 134k dl/30d | 1 | 30 | [Hugging Face](https://huggingface.co/datasets?sort=trending) |

</details>

<sub>21 more in [Data & analytics](industries/data-analytics.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-web-frontend"></a>

### Web & frontend

Browsers, front-end frameworks, CSS, web platform and the CDN layer. **41 items** · [full list →](industries/web-frontend.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | Discussions | Link to blog.magnolia-ca.eu | 248 pts · 38 comments | **2** <sub>Hacker News, Lobsters</sub> | 73 | [Hacker News](https://news.ycombinator.com/) |
| 2 | [gofiber/fiber](https://github.com/gofiber/fiber) | Repositories |  Express inspired web framework written in Go | 41k stars · +385 today | 1 | 60 | [GitHub trending](https://github.com/trending?since=daily) |
| 3 | [swiper](https://www.jsdelivr.com/package/npm/swiper) | CDN traffic | Served from the jsDelivr CDN | 4.5B hits/week | 1 | 60 | [jsDelivr](https://www.jsdelivr.com/statistics) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [bootstrap](https://www.jsdelivr.com/package/npm/bootstrap) | CDN traffic | Served from the jsDelivr CDN | 3.5B hits/week | 1 | 56 | [jsDelivr](https://www.jsdelivr.com/statistics) |
| 5 | [mermaid-js/mermaid](https://github.com/mermaid-js/mermaid) | Repositories | Generation of diagrams like flowcharts or sequence diagrams from text in a similar manner as markdown | 91.6k stars · +43 today | 1 | 54 | [GitHub trending](https://github.com/trending/typescript?since=daily) |
| 6 | [hls.js](https://www.jsdelivr.com/package/npm/hls.js) | CDN traffic | Served from the jsDelivr CDN | 2B hits/week | 1 | 52 | [jsDelivr](https://www.jsdelivr.com/statistics) |
| 7 | [yikart/AiToEarn](https://github.com/yikart/AiToEarn) | Repositories | Let's use AI to Earn! | 30.1k stars · +321 today | 1 | 48 | [GitHub trending](https://github.com/trending/typescript?since=daily) |
| 8 | [t8y2/dbx](https://github.com/t8y2/dbx) | Repositories | lightweight cross-platform database client for 100+ databases, including MySQL, PostgreSQL, SQLite, Redis… | 33.9k stars · +225 today | 1 | 48 | [GitHub trending](https://github.com/trending/rust?since=daily) |
| 9 | [emoji-datasource-apple](https://www.jsdelivr.com/package/npm/emoji-datasource-apple) | CDN traffic | Served from the jsDelivr CDN | 1.6B hits/week | 1 | 48 | [jsDelivr](https://www.jsdelivr.com/statistics) |
| 10 | [Offpunk, an offline-first command-line browser](https://offpunk.net/index.html) | Posts | #browsers | 22 score · 3 comments | 1 | 48 | [Lobsters](https://lobste.rs/) |

</details>

<sub>31 more in [Web & frontend](industries/web-frontend.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-mobile"></a>

### Mobile

iOS, Android, phones, wearables and app stores. **27 items** · [full list →](industries/mobile.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Own Your Phone](https://www.ownyourphone.org/) | Discussions | Link to ownyourphone.org | 1,789 pts · 512 comments | **2** <sub>Hacker News, Lobsters</sub> | 70 | [Hacker News](https://news.ycombinator.com/) |
| 2 | [morluto/rea](https://github.com/morluto/rea) | Repositories | Reverse engineer anything, Reimagine everything. | 503.2k stars · +1,215 today | 1 | 42 | [GitHub trending](https://github.com/trending/typescript?since=daily) |
| 3 | [ardia-browser/ardia](https://github.com/ardia-browser/ardia) | Repositories | Free, open-source Chromium browser with Arc's sidebar, Dia's polish, uBlock Origin, and a CLI for your own… | 4.7k stars · +143 today | 1 | 36 | [GitHub trending](https://github.com/trending/rust?since=daily) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B) | Models | image-text-to-text · transformers | 699 likes · 5.6k dl/30d | 1 | 32 | [Hugging Face](https://huggingface.co/models?sort=trending) |
| 5 | [Try the new Google Finance app on iOS for real-time market data and…](https://blog.google/products-and-platforms/products/search/google-finance-ios-app/) | Headlines | The new Google Finance app is now on iOS. | Google AI blog · 17 Dec 18:00 | 1 | 15 | [Google AI blog](https://blog.google/technology/ai/rss/) |
| 6 | [Hermes Mobile](https://www.producthunt.com/products/hermes-4) | Product launches | The official Hermes Agent app for iOS and Android | Featured launch | 1 | 15 | [Product Hunt](https://www.producthunt.com/) |
| 7 | [Googlebooks are getting a new Apps Lab for running Linux apps](https://www.theverge.com/tech/1058677/googlebooks-linux-apps-lab) | Headlines | Googlebooks just got an early preview of a new Apps Lab feature that lets you run Linux apps in their own… | The Verge · 17 Dec 23:00 | 1 | 15 | [The Verge](https://www.theverge.com/rss/index.xml) |
| 8 | [Germany sends Android device alerts to Keenadu malware victims](https://www.bleepingcomputer.com/news/security/germany-sends-android-device-alerts-to-keenadu-malware-victims/) | Headlines | Germany's Federal Office for Information Security (BSI) has sinkholed the Keenadu Android backdoor… | BleepingComputer · 17 Dec 18:32 | 1 | 15 | [BleepingComputer](https://www.bleepingcomputer.com/feed/) |
| 9 | [OpenAI rolls out its first ChatGPT app for Apple Watch with Dots…](https://9to5mac.com/2026/12/17/chatgpt-apple-watch-dots-mac-menu-bar/) | Headlines | OpenAI is rolling out its first ChatGPT app for Apple Watch. | 9to5Mac · 18 Dec 03:58 | 1 | 15 | [9to5Mac](https://9to5mac.com/feed/) |
| 10 | [9to5Mac Daily: December 17, 2026 – What’s next for Vision Pro?](https://9to5mac.com/2026/12/17/daily-december-17-2026/) | Headlines | Listen to a recap of the top stories of the day from 9to5Mac . | 9to5Mac · 18 Dec 00:25 | 1 | 15 | [9to5Mac](https://9to5mac.com/feed/) |

</details>

<sub>17 more in [Mobile](industries/mobile.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-markets-economy"></a>

### Markets & economy

Stocks, rates, inflation, central banks, earnings, funding rounds, M&A, IPOs and layoffs. **150 items** · [full list →](industries/markets-economy.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [degenview/degenview](https://github.com/degenview/degenview) | Repositories | Open-source TradingView alternative with Pine script support | 482 stars · +28 today | 1 | 54 | [GitHub trending](https://github.com/trending/rust?since=daily) |
| 2 | [LosaLosSantos/aurelio-finance](https://github.com/LosaLosSantos/aurelio-finance) | Repositories | Open-source personal finance app with an AI financial advisor: track your net worth, investments, ETFs, cash… | 331 stars · created 6 Oct | 1 | 50 | [GitHub](https://github.com/topics/fintech) |
| 3 | [Keycloak authentication bypass/account takeover vulnerability](https://nvd.nist.gov/vuln/detail/cve-2026-127227) | Discussions | Link to nvd.nist.gov | 336 pts · 100 comments | 1 | 27 | [Hacker News](https://news.ycombinator.com/) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [Shubhamkumartrichy/claude-trading-skills-india](https://github.com/Shubhamkumartrichy/claude-trading-skills-india) | Repositories | Claude Code skills for Indian stock market investors and traders — NSE/BSE analysis, F&O strategies… | 113 stars · created 31 Oct | 1 | 19 | [GitHub](https://github.com/topics/fintech) |
| 5 | [SCOUT: Task-Driven Robotic Ultrasound Scanning for Anatomical Target…](https://huggingface.co/papers/2612.25719) | Papers | A robot localizing a lumbar vertebra under a limited acquisition budget must choose each probe motion before… | 12 upvotes | 1 | 18 | [Hugging Face](https://huggingface.co/papers) |
| 6 | [WAMology: What Matters in World Action Modeling](https://arxiv.org/abs/2612.29375) | Papers | World action models (WAMs) jointly predict future video and actions, typically building on pretrained… | cs.RO · new | 1 | 15 | [arXiv](https://arxiv.org/) |
| 7 | [Undated but Datable: Masked Bond-Market News and the Limits of LLM…](https://arxiv.org/abs/2612.28838) | Papers | A common way to limit look-ahead bias in financial news backtests is to remove explicit dates, but even with… | q-fin.CP · new | 1 | 15 | [arXiv](https://arxiv.org/) |
| 8 | [New Report: Clean Energy Projects Will Provide $75 Billion to the…](https://cleantechnica.com/2026/12/17/new-report-clean-energy-projects-will-provide-75-billion-to-the-texas-economy/) | Headlines | AUSTIN, TX — Existing and expected utility-scale solar, wind, and battery storage projects will contribute… | CleanTechnica · 18 Dec 01:07 | 1 | 15 | [CleanTechnica](https://cleantechnica.com/feed/) |
| 9 | [Nike finds a win in ‘Grand Theft Auto’ merch, even as it reports…](https://www.modernretail.co/operations/nike-finds-a-win-in-grand-theft-auto-merch-even-as-it-reports-revenue-miss/?utm_campaign=modernretaildis&utm_medium=rss&utm_source=general-rss) | Headlines | Nike is celebrating sales of jerseys and sneakers tied to the recent release of "Grand Theft Auto VI." | Modern Retail · 18 Dec 00:46 | 1 | 15 | [Modern Retail](https://www.modernretail.co/feed/) |
| 10 | [Senator calls on retailers to keep tariff refunds out of executive…](https://www.retaildive.com/news/senator-calls-retailers-keep-tariff-refunds-out-of-executive-pay-packages/886164/) | Headlines | Edward Markey of Massachusetts sent letters to the leadership at companies with the biggest reimbursements… | Retail Dive · 17 Dec 18:13 | 1 | 15 | [Retail Dive](https://www.retaildive.com/feeds/news/) |

</details>

<sub>140 more in [Markets & economy](industries/markets-economy.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-fintech"></a>

### Fintech & payments

Banking, payments, lending, trading, insurance and finance infrastructure. **65 items** · [full list →](industries/fintech.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [degenview/degenview](https://github.com/degenview/degenview) | Repositories | Open-source TradingView alternative with Pine script support | 482 stars · +28 today | 1 | 54 | [GitHub trending](https://github.com/trending/rust?since=daily) |
| 2 | [LosaLosSantos/aurelio-finance](https://github.com/LosaLosSantos/aurelio-finance) | Repositories | Open-source personal finance app with an AI financial advisor: track your net worth, investments, ETFs, cash… | 331 stars · created 6 Oct | 1 | 50 | [GitHub](https://github.com/topics/fintech) |
| 3 | [Ngochiendev/vietqr-core](https://github.com/Ngochiendev/vietqr-core) | Repositories | Thư viện .NET & Web API hiệu năng cao xử lý mã QR thanh toán VietQR chuẩn NAPAS247 & EMVCo. | 159 stars · created 28 Oct | 1 | 44 | [GitHub](https://github.com/topics/fintech) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [Stellar-Kolo/kolo-frontend](https://github.com/Stellar-Kolo/kolo-frontend) | Repositories | Kolo's Stellar community savings web app: Next.js member and admin dashboards, with wallet and Soroban… | 128 stars · created 9 Oct | 1 | 38 | [GitHub](https://github.com/topics/fintech) |
| 5 | [Stellar-Pathfinder/stellar-pathfinder](https://github.com/Stellar-Pathfinder/stellar-pathfinder) | Repositories | A corridor-integrity monitor for the Stellar network. | 127 stars · created 6 Oct | 1 | 32 | [GitHub](https://github.com/topics/fintech) |
| 6 | [backfill-io/backfill](https://github.com/backfill-io/backfill) | Repositories | Accounting software that's actually fast and beautiful. | 114 stars · created 7 Dec | 1 | 25 | [GitHub](https://github.com/topics/fintech) |
| 7 | [Expensify/App](https://github.com/Expensify/App) | Repositories | Welcome to New Expensify: a complete re-imagination of financial collaboration, centered around chat. | 5.1k stars · +5 today | 1 | 24 | [GitHub trending](https://github.com/trending/typescript?since=daily) |
| 8 | [Shubhamkumartrichy/claude-trading-skills-india](https://github.com/Shubhamkumartrichy/claude-trading-skills-india) | Repositories | Claude Code skills for Indian stock market investors and traders — NSE/BSE analysis, F&O strategies… | 113 stars · created 31 Oct | 1 | 19 | [GitHub](https://github.com/topics/fintech) |
| 9 | [AFPA: Alternating FBSDE--PINN Algorithm for Structural Carbon…](https://arxiv.org/abs/2612.29093) | Papers | Structural models of emission trading systems determine the price of a carbon allowance based on market… | q-fin.CP · new | 1 | 15 | [arXiv](https://arxiv.org/) |
| 10 | [Optimal Insurance Design with an Intractable Claim under Dependence…](https://arxiv.org/abs/2612.28862) | Papers | We study optimal insurance for a primary loss alongside an uninsurable background risk with known marginals… | q-fin.MF · new | 1 | 15 | [arXiv](https://arxiv.org/) |

</details>

<sub>55 more in [Fintech & payments](industries/fintech.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-crypto-web3"></a>

### Crypto & web3

Cryptocurrencies, blockchains, DeFi, stablecoins and tokenisation. **45 items** · [full list →](industries/crypto-web3.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | Discussions | Link to blog.magnolia-ca.eu | 248 pts · 38 comments | **2** <sub>Hacker News, Lobsters</sub> | 73 | [Hacker News](https://news.ycombinator.com/) |
| 2 | [degenview/degenview](https://github.com/degenview/degenview) | Repositories | Open-source TradingView alternative with Pine script support | 482 stars · +28 today | 1 | 54 | [GitHub trending](https://github.com/trending/rust?since=daily) |
| 3 | [Stellar-Pathfinder/stellar-pathfinder](https://github.com/Stellar-Pathfinder/stellar-pathfinder) | Repositories | A corridor-integrity monitor for the Stellar network. | 127 stars · created 6 Oct | 1 | 32 | [GitHub](https://github.com/topics/fintech) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [Bitcoin (BTC)](https://www.coingecko.com/en/coins/bitcoin) | Crypto assets | Market-cap rank #1 | $44,747.85 · -0.8% 24h | 1 | 30 | [CoinGecko](https://www.coingecko.com/en/highlights/trending-crypto) |
| 5 | [Hyperliquid (HYPE)](https://www.coingecko.com/en/coins/hyperliquid) | Crypto assets | Market-cap rank #10 | $63.20 · -3.4% 24h | 1 | 28 | [CoinGecko](https://www.coingecko.com/en/highlights/trending-crypto) |
| 6 | [Zcash (ZEC)](https://www.coingecko.com/en/coins/zcash) | Crypto assets | Market-cap rank #11 | $643.91 · -3.1% 24h | 1 | 26 | [CoinGecko](https://www.coingecko.com/en/highlights/trending-crypto) |
| 7 | [Solana (SOL)](https://www.coingecko.com/en/coins/solana) | Crypto assets | Market-cap rank #7 | $55.62 · -0.3% 24h | 1 | 24 | [CoinGecko](https://www.coingecko.com/en/highlights/trending-crypto) |
| 8 | [Ethereum (ETH)](https://www.coingecko.com/en/coins/ethereum) | Crypto assets | Market-cap rank #2 | $1,427.78 · +1.7% 24h | 1 | 22 | [CoinGecko](https://www.coingecko.com/en/highlights/trending-crypto) |
| 9 | [Internet Computer (ICP)](https://www.coingecko.com/en/coins/internet-computer) | Crypto assets | Market-cap rank #71 | $1.45 · +2.9% 24h | 1 | 20 | [CoinGecko](https://www.coingecko.com/en/highlights/trending-crypto) |
| 10 | [EigenCloud (prev. EigenLayer) (EIGEN)](https://www.coingecko.com/en/coins/eigenlayer) | Crypto assets | Market-cap rank #270 | $0.074068 · +11.3% 24h | 1 | 18 | [CoinGecko](https://www.coingecko.com/en/highlights/trending-crypto) |

</details>

<sub>35 more in [Crypto & web3](industries/crypto-web3.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-health-biotech"></a>

### Health & biotech

Medicine, biology, pharma, health systems and medtech. **47 items** · [full list →](industries/health-biotech.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [heise3/ExtremaRank](https://github.com/heise3/ExtremaRank) | Repositories | Native R and Python sample-deletion robustness for omics: candidate certificates, minimum deletion bounds… | 264 stars · created 3 Oct | 1 | 48 | [GitHub](https://github.com/topics/bioinformatics) |
| 2 | [ssinder/bioinformatics-agent-skills](https://github.com/ssinder/bioinformatics-agent-skills) | Repositories | Agent Skills for computational biology — RNA-seq, single-cell, protein structure, molecular dynamics… | 132 stars · created 25 Oct | 1 | 44 | [GitHub](https://github.com/topics/bioinformatics) |
| 3 | [google/spindle](https://github.com/google/spindle) | Repositories | A fast rust+wasm genome browser | 128 stars · created 26 Nov | 1 | 39 | [GitHub](https://github.com/topics/bioinformatics) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [talharaziq/Advanced-Bioinformatics](https://github.com/talharaziq/Advanced-Bioinformatics) | Repositories | A free, hands-on bioinformatics roadmap from Linux, Python & R to RNA-seq, genomics, Bioconductor, and… | 102 stars · created 21 Oct | 1 | 34 | [GitHub](https://github.com/topics/bioinformatics) |
| 5 | [styczynski/bioseqdb](https://github.com/styczynski/bioseqdb) | Repositories | Genomic sequence storage, indexing and alignment inside PostgreSQL: https://bioseqdb.com/ | 90 stars · created 27 Sep | 1 | 29 | [GitHub](https://github.com/topics/bioinformatics) |
| 6 | [poplarity/GelFigure](https://github.com/poplarity/GelFigure) | Repositories | Turn a raw agarose gel image into a publication-ready figure in the browser. | 86 stars · created 18 Oct | 1 | 24 | [GitHub](https://github.com/topics/bioinformatics) |
| 7 | [hentablihamza/practical-biopython-course](https://github.com/hentablihamza/practical-biopython-course) | Repositories | Hands-on Biopython course: 12 beginner-to-intermediate Jupyter/Colab notebooks from sequences to BLAST… | 77 stars · created 24 Nov | 1 | 19 | [GitHub](https://github.com/topics/bioinformatics) |
| 8 | [CodeWithCJ/SparkyFitness](https://github.com/CodeWithCJ/SparkyFitness) | Repositories | SparkyFitness: Built for Families. | 7.4k stars · +151 today | 1 | 18 | [GitHub trending](https://github.com/trending/typescript?since=daily) |
| 9 | [Comparing approaches to screening for cognitive impairment during…](https://arxiv.org/abs/2612.29308) | Papers | Sleep disturbances are associated with early neurodegeneration, and polysomnography (PSG) captures… | q-bio.QM · new | 1 | 15 | [arXiv](https://arxiv.org/) |
| 10 | [MisLocus: A single-cell imaging benchmark for protein mislocalization](https://arxiv.org/abs/2612.29218) | Papers | Genetic variants that alter the location of proteins within cells can disrupt protein function and… | cs.CV · new | 1 | 15 | [arXiv](https://arxiv.org/) |

</details>

<sub>37 more in [Health & biotech](industries/health-biotech.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-robotics-hardware"></a>

### Robotics & hardware

Robots, drones, embedded devices and consumer hardware. **48 items** · [full list →](industries/robotics-hardware.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Own Your Phone](https://www.ownyourphone.org/) | Discussions | Link to ownyourphone.org | 1,789 pts · 512 comments | **2** <sub>Hacker News, Lobsters</sub> | 70 | [Hacker News](https://news.ycombinator.com/) |
| 2 | [KingKongRobotics/jumper](https://github.com/KingKongRobotics/jumper) | Repositories |  Jumper — an crab robot. | 3.4k stars · created 28 Sep | 1 | 60 | [GitHub](https://github.com/topics/robotics) |
| 3 | [COOK-E: Beyond Solo Tasks, Towards Human-Robot Collaboration in…](https://huggingface.co/papers/2612.27404) | Papers | Are current embodied policies ready to collaborate with real humans? | 36 upvotes | 1 | 55 | [Hugging Face](https://huggingface.co/papers) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [jushengzhang/robot-weight-debugging](https://github.com/jushengzhang/robot-weight-debugging) | Repositories | First release for Can LLMs Debug Robots by Editing Their Weights? | 805 stars · created 9 Nov | 1 | 54 | [GitHub](https://github.com/topics/robotics) |
| 5 | [commaai/openpilot](https://github.com/commaai/openpilot) | Repositories | openpilot is an operating system for robotics. | 65.5k stars · +218 today | 1 | 53 | [GitHub trending](https://github.com/trending?since=daily) |
| 6 | [PEAR-Go: Learning to Use Robots Efficiently](https://huggingface.co/papers/2612.29072) | Papers | Robot-use agents (RUAs) control robots with general-purpose reasoning models. | 26 upvotes | 1 | 48 | [Hugging Face](https://huggingface.co/papers) |
| 7 | [robosimstudio/robosimstudio](https://github.com/robosimstudio/robosimstudio) | Repositories | An open agentic toolkit for physics-based Real2Sim of Robot Manipulation Tasks | 778 stars · created 12 Oct | 1 | 48 | [GitHub](https://github.com/topics/robotics) |
| 8 | [kissqy/Microduck-kissqy](https://github.com/kissqy/Microduck-kissqy) | Repositories |  Microduck 飞特 HD1910 机器人鸭复刻：单脚独立实机、现成动作模型、中文中控、自制 HAT/IMU 与三步教程。正常复刻无需训练。Feetech HD1910 Microduck replica… | 659 stars · created 7 Oct | 1 | 42 | [GitHub](https://github.com/topics/robotics) |
| 9 | [vllm-project/vllm-ascend](https://github.com/vllm-project/vllm-ascend) | Repositories | Community maintained hardware plugin for vLLM on Huawei Ascend | 3.5k stars · +136 today | 1 | 40 | [GitHub trending](https://github.com/trending/python?since=daily) |
| 10 | [google-deepmind/robotics-antigravity-plugin](https://github.com/google-deepmind/robotics-antigravity-plugin) | Repositories | GDM Robotics Skills for agentic robotics workflows across simulation and real robots. | 584 stars · created 16 Nov | 1 | 36 | [GitHub](https://github.com/topics/robotics) |

</details>

<sub>38 more in [Robotics & hardware](industries/robotics-hardware.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-semiconductors"></a>

### Semiconductors & chips

Chip design, fabs, GPUs, accelerators and the supply chain. **67 items** · [full list →](industries/semiconductors.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Tell HN: Opus5.5 safeguards trigger when asking about Huawei GPU…](https://news.ycombinator.com/item?id=50933107) | Discussions | Discussion thread on HN | 730 pts · 335 comments | 1 | 60 | [Hacker News](https://news.ycombinator.com/ask) |
| 2 | [nvidia/simready-assets](https://huggingface.co/datasets/nvidia/simready-assets) | Datasets | Welcome to NVIDIA SimReady Assets Welcome to NVIDIA's open-source SimReady Assets… | 2,457 likes · 2.4M dl/30d | 1 | 15 | [Hugging Face](https://huggingface.co/datasets?sort=trending) |
| 3 | [Hybrid Analytic Differentiability for Physics Simulation](https://arxiv.org/abs/2612.29429) | Papers | GPU-batched differentiable simulators usually obtain gradients through source-to-source auto-differentiation… | cs.RO · new | 1 | 15 | [arXiv](https://arxiv.org/) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [Arabic ASR with NVIDIA Nemotron 3.5 Transcribe: Why the Prompt…](https://huggingface.co/blog/nvidia/nemotron-transcribe-arabic-prompts) | Headlines | — | Hugging Face blog · 18 Dec 06:00 | 1 | 15 | [Hugging Face blog](https://huggingface.co/blog/feed.xml) |
| 5 | [torch](https://pypi.org/project/torch/) | Packages | Tensors and Dynamic neural networks in Python with strong GPU acceleration | 13M dl/week | 1 | 15 | [PyPI](https://pypi.org/) |
| 6 | [Sources: Huawei tells suppliers it aims to double AI chip shipments…](https://www.techmeme.com/261218/p3#a261218p3) | Headlines | Reuters : Sources: Huawei tells suppliers it aims to double AI chip shipments to 2M+ in 2027, but asks some… | Techmeme · 18 Dec 07:15 | 1 | 15 | [Techmeme](https://www.techmeme.com/feed.xml) |
| 7 | [Japanese auto chipmaker Renesas agrees to buy US software company…](https://www.techmeme.com/261218/p2#a261218p2) | Headlines | Mayumi Negishi / Bloomberg : Japanese auto chipmaker Renesas agrees to buy US software company Aras Corp… | Techmeme · 18 Dec 06:55 | 1 | 15 | [Techmeme](https://www.techmeme.com/feed.xml) |
| 8 | [Senate Panel Threatens to Compel Nvidia’s Board Chair to Testify…](https://decrypt.co/385333/senate-panel-threatens-nvidia-board-testify-ai-chip-exports-china) | Headlines | Senators also want to hear from all three directors Nvidia put in charge of overseeing export controls a… | Decrypt · 17 Dec 22:35 | 1 | 15 | [Decrypt](https://decrypt.co/feed) |
| 9 | [Could Hardwired Hardware Pause Frontier AI Development?](https://spectrum.ieee.org/hardwired-pause-ai-frontier-models) | Headlines | In 2023, an open letter calling for a six-month halt to training the most powerful AI models was published. | IEEE Spectrum Semiconductors · 17 Dec 15:00 | 1 | 15 | [IEEE Spectrum Semiconductors](https://spectrum.ieee.org/feeds/topic/semiconductors.rss) |
| 10 | [STMicro Hopes Its Manufacturing Expertise Will Unlock Optical…](https://www.eetimes.com/stmicro-hopes-its-manufacturing-expertise-will-unlock-optical-connectivity-for-ai/) | Headlines | Acquiring Almae's laser capabilities, STMicroelectronics aims to scale InP production to meet growing demand… | EE Times · 17 Dec 20:10 | 1 | 15 | [EE Times](https://www.eetimes.com/feed/) |

</details>

<sub>57 more in [Semiconductors & chips](industries/semiconductors.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-climate-energy"></a>

### Climate & energy

Clean energy, grids, EVs, batteries, oil and gas, and climate. **33 items** · [full list →](industries/climate-energy.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [AFPA: Alternating FBSDE--PINN Algorithm for Structural Carbon…](https://arxiv.org/abs/2612.29093) | Papers | Structural models of emission trading systems determine the price of a carbon allowance based on market… | q-fin.CP · new | 1 | 15 | [arXiv](https://arxiv.org/) |
| 2 | [Meta’s massive AI data center is putting Congress’ new permitting…](https://www.theverge.com/ai-artificial-intelligence/1058774/meta-ai-data-center-baaja-permitting-law) | Headlines | To power Meta's planned data center in rural Louisiana, local utility Entergy wants to build seven new… | The Verge · 18 Dec 03:01 | 1 | 15 | [The Verge](https://www.theverge.com/rss/index.xml) |
| 3 | [Congress found a guy they’re madder at than Jensen Huang](https://www.theverge.com/policy/1058656/commerce-secretary-howard-lutnick-senate-hearing) | Headlines | Commerce Secretary Howard Lutnick confronted a skeptical - and often openly contemptuous - bipartisan panel… | The Verge · 17 Dec 22:56 | 1 | 15 | [The Verge](https://www.theverge.com/rss/index.xml) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [Nation’s first carbon-capture gas plant sparks backlash in Illinois](https://www.canarymedia.com/articles/carbon-capture/nations-first-carbon-capture-plant-backlash) | Headlines | Construction started last week on the nation’s first natural gas power plant that aims to capture and… | Canary Media · 17 Dec 23:00 | 1 | 15 | [Canary Media](https://www.canarymedia.com/rss.rss) |
| 5 | [The long, slow boil of California’s rooftop solar market](https://www.canarymedia.com/articles/solar/long-slow-boil-california-solar) | Headlines | This is California Wire , a weekly newsletter from Jeff St. John on the state’s clean energy transition. | Canary Media · 17 Dec 17:00 | 1 | 15 | [Canary Media](https://www.canarymedia.com/rss.rss) |
| 6 | [Could wind and solar reinvigorate this rural Indiana county?](https://www.canarymedia.com/articles/clean-energy/wind-solar-revitalize-rural-county) | Headlines | NEWTON COUNTY, Ind. — Mike Blanding could easily have left Newton County behind. His family’s roots in this… | Canary Media · 17 Dec 09:30 | 1 | 15 | [Canary Media](https://www.canarymedia.com/rss.rss) |
| 7 | [A long-fought plan to burn wood for power finally dies in…](https://www.canarymedia.com/articles/emissions-reduction/long-fought-plan-to-burn-wood-dies) | Headlines | A developer’s 18-year quest to build a wood-burning power plant in a Massachusetts city known for its high… | Canary Media · 16 Dec 21:00 | 1 | 15 | [Canary Media](https://www.canarymedia.com/rss.rss) |
| 8 | [Fervo gets $4.8B boost from Trump’s DOE to expand next-gen geothermal](https://www.canarymedia.com/articles/geothermal/fervo-loan-doe-energy-dominance-financing-enhanced-geothermal-utah) | Headlines | Fervo Energy has secured a $4.8 billion loan commitment from the U.S. Department of Energy to expand its… | Canary Media · 16 Dec 20:51 | 1 | 15 | [Canary Media](https://www.canarymedia.com/rss.rss) |
| 9 | [Can small modular reactors overcome setbacks and revive nuclear power?](https://www.canarymedia.com/articles/nuclear/small-modular-reactors-nuclear-ge-vernova-hitachi-darlington-ontario) | Headlines | America’s nuclear power industry has a problem: Its output has barely budged in decades. | Canary Media · 16 Dec 09:30 | 1 | 15 | [Canary Media](https://www.canarymedia.com/rss.rss) |
| 10 | [Colorado is offering up to $7,500 off a new EV – but there’s a catch](https://electrek.co/2026/12/17/colorado-is-offering-up-to-7500-off-a-new-ev-but-theres-a-catch/) | Headlines | Colorado is bumping up its EV tax credit on January 1, and if you’re lucky enough to get picked for the… | Electrek · 18 Dec 00:36 | 1 | 15 | [Electrek](https://electrek.co/feed/) |

</details>

<sub>23 more in [Climate & energy](industries/climate-energy.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-ecommerce-retail"></a>

### E-commerce & retail

Online and physical retail, marketplaces, logistics and shopping. **40 items** · [full list →](industries/ecommerce-retail.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Conic Reformulations and Lagrangian Decomposition for the…](https://arxiv.org/abs/2612.28446) | Papers | A multiproduct newsvendor problem is considered in which a retailer simultaneously selects the product types… | math.OC · new | 1 | 15 | [arXiv](https://arxiv.org/) |
| 2 | [Over a dozen Australian retailers, including outdoor outfitter…](https://www.techmeme.com/261217/p69#a261217p69) | Headlines | Angus Whitley / Bloomberg : Over a dozen Australian retailers, including outdoor outfitter Kathmandu… | Techmeme · 18 Dec 05:35 | 1 | 15 | [Techmeme](https://www.techmeme.com/feed.xml) |
| 3 | [NYC passes Delivery Protection Act that would limit Amazon’s…](https://www.theverge.com/policy/1058863/new-york-city-delivery-protection-act-passed-amazon) | Headlines | The New York City Council approved the Delivery Protection Act on Thursday, which the New York Times says… | The Verge · 18 Dec 00:52 | 1 | 15 | [The Verge](https://www.theverge.com/rss/index.xml) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [How Walmart is testing the premium beauty proposition](https://www.modernretail.co/marketing/how-walmart-is-testing-the-premium-beauty-proposition/?utm_campaign=modernretaildis&utm_medium=rss&utm_source=general-rss) | Headlines | FabFitFun is bringing prestige beauty to Walmart’s shelves—and giving the big-box giant a low-risk way to… | Modern Retail · 18 Dec 06:00 | 1 | 15 | [Modern Retail](https://www.modernretail.co/feed/) |
| 5 | [Nike finds a win in ‘Grand Theft Auto’ merch, even as it reports…](https://www.modernretail.co/operations/nike-finds-a-win-in-grand-theft-auto-merch-even-as-it-reports-revenue-miss/?utm_campaign=modernretaildis&utm_medium=rss&utm_source=general-rss) | Headlines | Nike is celebrating sales of jerseys and sneakers tied to the recent release of "Grand Theft Auto VI." | Modern Retail · 18 Dec 00:46 | 1 | 15 | [Modern Retail](https://www.modernretail.co/feed/) |
| 6 | [Unpacked: The cart abandonment crisis and how agentic commerce helps…](https://www.modernretail.co/sponsored/unpacked-the-cart-abandonment-crisis-and-how-agentic-commerce-helps-solve-it/?utm_campaign=modernretaildis&utm_medium=rss&utm_source=general-rss) | Headlines | This Unpacked guide, sponsored by Swap, examines the persistent challenge of cart abandonment, the friction… | Modern Retail · 17 Dec 21:08 | 1 | 15 | [Modern Retail](https://www.modernretail.co/feed/) |
| 7 | [How THC brands are pivoting following the federal hemp ban](https://www.modernretail.co/operations/how-thc-brands-are-pivoting-following-the-federal-hemp-ban/?utm_campaign=modernretaildis&utm_medium=rss&utm_source=general-rss) | Headlines | The federal hemp ban pushes THC brands toward pivots like offering zero-THC kanna and kava as they prepare… | Modern Retail · 17 Dec 06:00 | 1 | 15 | [Modern Retail](https://www.modernretail.co/feed/) |
| 8 | [Marketers seeking distinctive ads mull limits of creator-led…](https://www.modernretail.co/marketing/marketers-seeking-distinctive-ads-mull-limits-of-creator-led-production/?utm_campaign=modernretaildis&utm_medium=rss&utm_source=general-rss) | Headlines | Brands are paying more for creators to produce their ads, but can they balance the hands-off approach… | Modern Retail · 17 Dec 06:00 | 1 | 15 | [Modern Retail](https://www.modernretail.co/feed/) |
| 9 | [USA Fencing is courting luxury brands ahead of the 2028 Olympics](https://www.modernretail.co/marketing/usa-fencing-is-courting-luxury-brands-ahead-of-the-2028-olympics/?utm_campaign=modernretaildis&utm_medium=rss&utm_source=general-rss) | Headlines | With Brittny and Jenson Button as global ambassadors, USA Fencing is betting on luxury hospitality, an… | Modern Retail · 16 Dec 06:00 | 1 | 15 | [Modern Retail](https://www.modernretail.co/feed/) |
| 10 | [New York City passes bill tightening oversight on Amazon delivery…](https://www.retaildive.com/news/new-york-city-passes-bill-tightening-oversight-on-amazon-delivery-model/886254/) | Headlines | Amazon has threatened to move last-mile operations out of the city if the Delivery Protection Act passed. | Retail Dive · 17 Dec 23:01 | 1 | 15 | [Retail Dive](https://www.retaildive.com/feeds/news/) |

</details>

<sub>30 more in [E-commerce & retail](industries/ecommerce-retail.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-gaming-xr"></a>

### Gaming & XR

Games, studios, engines, consoles and VR/AR. **26 items** · [full list →](industries/gaming-xr.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [horizon-rust/horizon](https://github.com/horizon-rust/horizon) | Repositories | Minecraft 26.3 rewritten in Rust. | 15.2k stars · +539 today | 1 | 24 | [GitHub trending](https://github.com/trending/rust?since=daily) |
| 2 | [Zaneris/passenger](https://github.com/Zaneris/passenger) | Repositories | A free, open-source IDE for C# and .NET on Windows, macOS and Linux: step back debugging, Hot Reload, a CPU… | 2.2k stars · +386 today | 1 | 16 | [GitHub trending](https://github.com/trending?since=daily) |
| 3 | [A look at Africa's growing "gold farming" industry, where Chinese…](https://www.techmeme.com/261217/p68#a261217p68) | Headlines | BBC : A look at Africa's growing “gold farming” industry, where Chinese gamers pay young Africans to play… | Techmeme · 18 Dec 04:50 | 1 | 15 | [Techmeme](https://www.techmeme.com/feed.xml) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [Nike finds a win in ‘Grand Theft Auto’ merch, even as it reports…](https://www.modernretail.co/operations/nike-finds-a-win-in-grand-theft-auto-merch-even-as-it-reports-revenue-miss/?utm_campaign=modernretaildis&utm_medium=rss&utm_source=general-rss) | Headlines | Nike is celebrating sales of jerseys and sneakers tied to the recent release of "Grand Theft Auto VI." | Modern Retail · 18 Dec 00:46 | 1 | 15 | [Modern Retail](https://www.modernretail.co/feed/) |
| 5 | [GTA 6 stole the most players from Minecraft](https://www.gamesindustry.biz/gta-6-stole-the-most-players-from-minecraft) | Headlines | The analytics firm Ampere Analysis has conducted a study of the games that players switched over from to… | GamesIndustry.biz · 17 Dec 18:51 | 1 | 15 | [GamesIndustry.biz](https://www.gamesindustry.biz/feed) |
| 6 | [GTA 6 tops Newzoo's November console revenue and MAU charts after 12…](https://www.gamesindustry.biz/gta-6-tops-newzoos-november-console-revenue-and-mau-charts-after-12-days-on-sale) | Headlines | Grand Theft Auto 6 topped Newzoo's console revenue and MAU charts for November after just 12 days on sale. | GamesIndustry.biz · 17 Dec 16:02 | 1 | 15 | [GamesIndustry.biz](https://www.gamesindustry.biz/feed) |
| 7 | [GTA 6 and Ocarina of Time boost US video game spending 31% to…](https://www.gamesindustry.biz/gta-6-and-ocarina-of-time-boost-us-video-game-spending-31-to-714bn-in-november-2026) | Headlines | Grand Theft Auto 6 and The Legend of Zelda: Ocarina of Time remake drove US video game spending, rising 31%… | GamesIndustry.biz · 17 Dec 15:00 | 1 | 15 | [GamesIndustry.biz](https://www.gamesindustry.biz/feed) |
| 8 | [The 11 biggest games industry stories of 2026 \| Year in Review](https://www.gamesindustry.biz/the-11-biggest-games-industry-stories-of-2026-year-in-review) | Headlines | This week, GamesIndustry.biz is looking back over an eventful 2026, which saw continued cutbacks at some of… | GamesIndustry.biz · 17 Dec 12:54 | 1 | 15 | [GamesIndustry.biz](https://www.gamesindustry.biz/feed) |
| 9 | [GameMaker announces layoffs to provide a "more sustainable future"…](https://www.gamesindustry.biz/gamemaker-announces-layoffs-to-provide-a-more-sustainable-future-for-its-cross-platform-engine) | Headlines | Cross-platform game engine GameMaker has announced changes to its business model, resulting in an… | GamesIndustry.biz · 17 Dec 12:21 | 1 | 15 | [GamesIndustry.biz](https://www.gamesindustry.biz/feed) |
| 10 | [Halo Studios head Pierre Hintze departs, exec producer Damon Conn…](https://www.gamesindustry.biz/pierre-hintze-exits-halo-studios-exec-producer-damon-conn-and-director-of-operations-angela-hession-appointed-as-co-heads) | Headlines | Pierre Hintze is stepping down as head of Halo Studios , with executive producer Damon Conn and director of… | GamesIndustry.biz · 17 Dec 10:41 | 1 | 15 | [GamesIndustry.biz](https://www.gamesindustry.biz/feed) |

</details>

<sub>16 more in [Gaming & XR](industries/gaming-xr.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-enterprise-saas"></a>

### Enterprise SaaS & productivity

Business software, productivity, collaboration and the enterprise market. **14 items** · [full list →](industries/enterprise-saas.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Vyber07/cyber-security](https://huggingface.co/datasets/Vyber07/cyber-security) | Datasets | Cybersecurity AI Knowledge Base — PhD-Level Dataset Overview This is the most… | 3,576 likes · 166.4k dl/30d | 1 | 60 | [Hugging Face](https://huggingface.co/datasets?sort=trending) |
| 2 | [backfill-io/backfill](https://github.com/backfill-io/backfill) | Repositories | Accounting software that's actually fast and beautiful. | 114 stars · created 7 Dec | 1 | 25 | [GitHub](https://github.com/topics/fintech) |
| 3 | [The BESSER method: a Low-Code Workflow for Reliable Agentic…](https://arxiv.org/abs/2612.29338) | Papers | Low-code platforms generate reliable code from models, but their modeling languages cannot express every… | cs.SE · new | 1 | 15 | [arXiv](https://arxiv.org/) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [Critical ServiceNow AI Platform Bug Exploited in Attacks Allows…](https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html) | Headlines | ServiceNow has shipped updates to fix three security flaws in the ServiceNow AI Platform, including one… | The Hacker News · 18 Dec 06:21 | 1 | 15 | [The Hacker News](https://feeds.feedburner.com/TheHackersNews) |
| 5 | [Nvidia reportedly pauses AI chip shipments to China](https://techcrunch.com/2026/12/15/nvidia-reportedly-pauses-ai-chip-shipments-to-china/) | Headlines | Nvidia is pausing shipments of several AI chips to China, even though it is technically permitted to sell… | TechCrunch Enterprise · 15 Dec 16:11 | 1 | 15 | [TechCrunch Enterprise](https://techcrunch.com/category/enterprise/feed/) |
| 6 | [Oracle said it immediately sold Microsoft’s abandoned GPUs](https://techcrunch.com/2026/12/14/oracle-said-it-immediately-sold-microsofts-abandoned-gpus/) | Headlines | Oracle confirmed on Monday that Microsoft wound down a large contract to use Oracle's cloud. | TechCrunch Enterprise · 15 Dec 02:06 | 1 | 15 | [TechCrunch Enterprise](https://techcrunch.com/category/enterprise/feed/) |
| 7 | [Oracle thumbs its nose at AI bears, says it’s ‘fully funded’ through…](https://techcrunch.com/2026/12/14/oracle-thumbs-its-nose-at-ai-bears-says-its-fully-funded-through-2030-for-its-ai-build-out/) | Headlines | Still, Oracle's remaining performance obligations illustrate the gap between capital expenditures and revenue. | TechCrunch Enterprise · 15 Dec 01:46 | 1 | 15 | [TechCrunch Enterprise](https://techcrunch.com/category/enterprise/feed/) |
| 8 | [Microsoft is investigating a new outage affecting Microsoft 365…](https://techcrunch.com/2026/12/14/microsoft-is-investigating-a-new-outage-affecting-microsoft-365-services-including-teams/) | Headlines | Microsoft says most reports are coming from Europe as it works to restore access to Teams, SharePoint… | TechCrunch Enterprise · 14 Dec 18:49 | 1 | 15 | [TechCrunch Enterprise](https://techcrunch.com/category/enterprise/feed/) |
| 9 | [AvePoint expands Microsoft partnership to govern enterprise AI…](https://news.google.com/rss/articles/CBMiwwFBVV95cUxPRm5MNTJYSmZqYTkzXzFaNmdzOUxkLTdUQkxJSzJtSjZzbzVnd0VaVFNwN0xBbDhZQUQ0SVBhbkZ6UUhLZFhVUHZiU3BTMGlocXZoOXVuZGVnX09tNG5nTTVTLWh6MkJmaGRfOFI3djg2UEI2QjdoVnF6TkFEdjVBRTVFajZPZG9YSjc2NkZwRWZ5UjRqaldqc19YX3hLeEFILVFiajZfTDM5Q0dsSU1rV09sbU1NdElaRTdFRERhYi1XVFk?oc=5) | Headlines | Headline via Google News (scanx.trade) | scanx.trade · 17 Dec 20:11 | 1 | 15 | [Google News](https://news.google.com/search?q=%22Microsoft+AI%22+OR+%22Microsoft+Copilot%22&hl=en-US&gl=US&ceid=US%3Aen) |
| 10 | [Microsoft 365 Copilot quarterly subscriber growth slows sharply, The…](https://news.google.com/rss/articles/CBMivAFBVV95cUxNZ3N6NUJ6X3I5eVEzbTVDUTYxY2JKN01GaXpoRVJNNXE3TEg0T0RMWWJkQWRpQURtVEQwQTExcVNwTFNXNGZTd1lfUkdPYnREN1VaM1dkVDh1M0R2SWNacjBhUkZYU3VWSlZWcE1NOG03SV9ZUTlsMklsdFVuUWlQTEtqR1hGdFhtc3NlSEUzbm4yb3o5TXRMOW05Tjg0NjhwcmMxZHZIQTVlVzlzaVhRcVlmNGtlRk5zekpEeA?oc=5) | Headlines | Headline via Google News (Reuters) | Reuters · 17 Dec 19:24 | 1 | 15 | [Google News](https://news.google.com/search?q=%22Microsoft+AI%22+OR+%22Microsoft+Copilot%22&hl=en-US&gl=US&ceid=US%3Aen) |

</details>

<sub>4 more in [Enterprise SaaS & productivity](industries/enterprise-saas.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-education"></a>

### Education

Schools, universities, edtech, courses and learning resources. **18 items** · [full list →](industries/education.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [talharaziq/Advanced-Bioinformatics](https://github.com/talharaziq/Advanced-Bioinformatics) | Repositories | A free, hands-on bioinformatics roadmap from Linux, Python & R to RNA-seq, genomics, Bioconductor, and… | 102 stars · created 21 Oct | 1 | 34 | [GitHub](https://github.com/topics/bioinformatics) |
| 2 | [hentablihamza/practical-biopython-course](https://github.com/hentablihamza/practical-biopython-course) | Repositories | Hands-on Biopython course: 12 beginner-to-intermediate Jupyter/Colab notebooks from sequences to BLAST… | 77 stars · created 24 Nov | 1 | 19 | [GitHub](https://github.com/topics/bioinformatics) |
| 3 | [After Reading and Writing: Why the Essay Was Always a Proxy for…](https://www.edsurge.com/news/after-reading-and-writing-why-the-essay-was-always-a-proxy-for-something-else) | Headlines | Assignments that stretch student thinking must change at the pace of technology. | EdSurge · 17 Dec 01:00 | 1 | 15 | [EdSurge](https://www.edsurge.com/articles_rss) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [New Research Reveals What It Really Takes to Reach Students and…](https://www.edsurge.com/news/new-research-reveals-what-it-really-takes-to-reach-students-and-families) | Headlines | Two conversations about the latest education research and the difference between sending something and… | EdSurge · 16 Dec 01:00 | 1 | 15 | [EdSurge](https://www.edsurge.com/articles_rss) |
| 5 | [Google Reverses Course and Will Allow Schools to Separate AI from…](https://www.edsurge.com/news/google-reverses-course-and-will-allow-schools-to-separate-ai-from-search) | Headlines | The tech giant will change its policy, and pay $1 billion, as part of a settlement agreement with the FTC… | EdSurge · 16 Dec 01:00 | 1 | 15 | [EdSurge](https://www.edsurge.com/articles_rss) |
| 6 | [What AI Can’t Measure: Building Belonging in a New Kind of School](https://www.edsurge.com/news/what-ai-cant-measure-building-belonging-in-a-new-kind-of-school) | Headlines | Preparing students for an AI-driven future requires prioritizing connection and community over metrics and… | EdSurge · 16 Dec 01:00 | 1 | 15 | [EdSurge](https://www.edsurge.com/articles_rss) |
| 7 | [Phone Bans Bring New Edtech Challenge for Administrators: What’s the…](https://www.edsurge.com/news/phone-bans-bring-new-edtech-challenge-for-administrators-whats-the-best-way-to-enforce-the-rules) | Headlines | Geofencing apps, signal-blocking bags and smart lockers promise ease, but most schools rely on cheaper… | EdSurge · 15 Dec 01:00 | 1 | 15 | [EdSurge](https://www.edsurge.com/articles_rss) |
| 8 | [Parents Who Distrust AI in Classrooms Have a Point. Here’s the Bar…](https://www.edsurge.com/news/parents-who-distrust-ai-in-classrooms-have-a-point-heres-the-bar-edtech-should-clear) | Headlines | Vendors should have to prove their AI products improve learning, protect student data and leave teachers in… | EdSurge · 14 Dec 01:00 | 1 | 15 | [EdSurge](https://www.edsurge.com/articles_rss) |
| 9 | [Inside the Coding Tests Google, Meta and Netflix Use: What Happens…](https://www.classcentral.com/report/codesignal-coding-tests/) | Headlines | Entry-level hiring is down, and AI tools now write much of the code. | Class Central · 17 Dec 09:45 | 1 | 15 | [Class Central](https://www.classcentral.com/report/feed/) |
| 10 | [The 250 Most Popular Online Courses (2027 Edition)](https://www.classcentral.com/report/most-popular-courses-2027/) | Headlines | Google's AI course is this year's most popular new course, with about 2 million enrollments, more than five… | Class Central · 15 Dec 18:46 | 1 | 15 | [Class Central](https://www.classcentral.com/report/feed/) |

</details>

<sub>8 more in [Education](industries/education.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-media-creator"></a>

### Media & creator economy

News media, video, streaming, music, social platforms and creators. **55 items** · [full list →](industries/media-creator.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [ai](https://www.npmjs.com/package/ai) | Packages | The TypeScript AI library by Vercel. | 51.4M dl/week | 1 | 54 | [npm](https://www.npmjs.com/) |
| 2 | [ACE-Music/ACE-Music-V1-Flash](https://huggingface.co/spaces/ACE-Music/ACE-Music-V1-Flash) | Demos (Spaces) | Full songs from a description and lyrics, streamed live | 94 likes | 1 | 50 | [Hugging Face](https://huggingface.co/spaces?sort=trending) |
| 3 | [ACE-Music/ACE-Music-V1-Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash) | Models | text-to-audio · ace-music | 1,104 likes · 9k dl/30d | 1 | 48 | [Hugging Face](https://huggingface.co/models?sort=trending) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [@ai-sdk/openai](https://www.npmjs.com/package/@ai-sdk/openai) | Packages | OpenAI provider for the AI SDK — use OpenAI models in TypeScript with typed structured outputs, streaming… | 27.2M dl/week | 1 | 45 | [npm](https://www.npmjs.com/) |
| 5 | [@ai-sdk/anthropic](https://www.npmjs.com/package/@ai-sdk/anthropic) | Packages | Anthropic provider for the AI SDK — use Claude models in TypeScript with typed structured outputs… | 27M dl/week | 1 | 42 | [npm](https://www.npmjs.com/) |
| 6 | [Devine Lu Linvega - Computers in Amber \| Øredev 2026](https://www.youtube.com/watch?v=LctBimd4ewk) | Posts | #games, #retrocomputing, #video | 37 score · 0 comments | 1 | 40 | [Lobsters](https://lobste.rs/) |
| 7 | [DeFormer: Latent-Based Music Source Separation Beyond Four Stems](https://huggingface.co/papers/2612.27220) | Papers | In music source separation, we aim to decompose a stereo music recording into a set of individual audio… | 15 upvotes | 1 | 37 | [Hugging Face](https://huggingface.co/papers) |
| 8 | [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | Repositories | Cinematic launch films and motion design from code, directed by your coding agent. | 3.1k stars · +812 today | 1 | 36 | [GitHub trending](https://github.com/trending/typescript?since=daily) |
| 9 | [talharaziq/Advanced-Bioinformatics](https://github.com/talharaziq/Advanced-Bioinformatics) | Repositories | A free, hands-on bioinformatics roadmap from Linux, Python & R to RNA-seq, genomics, Bioconductor, and… | 102 stars · created 21 Oct | 1 | 34 | [GitHub](https://github.com/topics/bioinformatics) |
| 10 | [@ai-sdk/google](https://www.npmjs.com/package/@ai-sdk/google) | Packages | Google Generative AI provider for the AI SDK — use Gemini models in TypeScript with typed structured… | 15.6M dl/week | 1 | 30 | [npm](https://www.npmjs.com/) |

</details>

<sub>45 more in [Media & creator economy](industries/media-creator.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-space-mobility"></a>

### Space & mobility

Launches, satellites, aviation, autonomous vehicles and transport. **37 items** · [full list →](industries/space-mobility.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Tesla Cybercab crash in Texas comes amid robotaxi expansion](https://techcrunch.com/2026/12/17/tesla-cybercab-crash-in-texas-comes-amid-robotaxi-expansion/) | Headlines | The single-vehicle crash, which did not result in any injuries, occurred in a recently expanded service area. | TechCrunch · 17 Dec 23:55 | **2** <sub>TechCrunch, TechCrunch Transportation</sub> | 28 | [TechCrunch](https://techcrunch.com/feed/) |
| 2 | [VW spinoff Scout Motors will build an off-road Audi for the US market](https://techcrunch.com/2026/12/17/vw-spinoff-scout-motors-will-build-an-off-road-audi-for-the-us-market/) | Headlines | The announcement Thursday marks a new role for Scout Motors as a contract manufacturer. | TechCrunch · 17 Dec 22:03 | **2** <sub>TechCrunch, TechCrunch Transportation</sub> | 28 | [TechCrunch](https://techcrunch.com/feed/) |
| 3 | [DangerWorld for Safer Policy: Learning Safety-critical World Models…](https://arxiv.org/abs/2612.29367) | Papers | World models offer a scalable way to generate autonomous driving scenarios for policy training and evaluation. | cs.RO · new | 1 | 15 | [arXiv](https://arxiv.org/) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [Detecting microplate batch effects during closed-loop experiments in…](https://arxiv.org/abs/2612.29045) | Papers | Many self-driving laboratories (SDLs) for the life sciences conduct experiments in multi well plates… | q-bio.QM · new | 1 | 15 | [arXiv](https://arxiv.org/) |
| 5 | [Using space to fix the weather forecast with Rei Goffer](https://spacenews.com/using-space-to-fix-the-weather-forecast-with-rei-goffer/) | Headlines | In this episode, SpaceNews’ Jason Rainbow interviews Rei Goffer, co-founder and chief strategy officer at… | SpaceNews · 17 Dec 19:31 | 1 | 15 | [SpaceNews](https://spacenews.com/feed/) |
| 6 | [Spirit Electronics Aligns with ForwardEdge ASIC to Strengthen Its…](https://spacenews.com/spirit-electronics-aligns-with-forwardedge-asic-to-strengthen-its-domestic-semiconductor-ecosystem/) | Headlines | PHOENIX, AZ, 17 December 2026 — Spirit Electronics, a vertically integrated electronics design and… | SpaceNews · 17 Dec 17:00 | 1 | 15 | [SpaceNews](https://spacenews.com/feed/) |
| 7 | [Moog to Provide Cruise Stage Thrusters for NASA’s SkyFall Mars Mission](https://spacenews.com/moog-to-provide-cruise-stage-thrusters-for-nasas-skyfall-mars-mission/) | Headlines | East Aurora, NY — Moog Inc. (NYSE: MOG.A and MOG.B) has been selected by NASA’s Jet Propulsion Laboratory… | SpaceNews · 17 Dec 16:52 | 1 | 15 | [SpaceNews](https://spacenews.com/feed/) |
| 8 | [MVPCU: The Game-Changing Centralized Power Conditioning Unit](https://spacenews.com/mvpcu-the-game-changing-centralized-power-conditioning-unit/) | Headlines | Designed to support the full spectrum of satellite platforms from lower-cost, highly adaptable SmallGEO… | SpaceNews · 16 Dec 20:02 | 1 | 15 | [SpaceNews](https://spacenews.com/feed/) |
| 9 | [Seagate Space and LEAP Partner to Expand Offshore Launch Capabilities](https://spacenews.com/seagate-space-and-leap-partner-to-expand-offshore-launch-capabilities/) | Headlines | PETERSBURG, FL – December 16, 2026 – Seagate Space Corporation and LEAP have signed a Memorandum of… | SpaceNews · 16 Dec 16:00 | 1 | 15 | [SpaceNews](https://spacenews.com/feed/) |
| 10 | [The Space Industry’s Next Giant Leap Starts at Purdue](https://spacenews.com/the-space-industrys-next-giant-leap-starts-at-purdue/) | Headlines | For generations, Purdue University has helped educate and train the professionals at the heart of America’s… | SpaceNews · 16 Dec 16:00 | 1 | 15 | [SpaceNews](https://spacenews.com/feed/) |

</details>

<sub>27 more in [Space & mobility](industries/space-mobility.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-policy-regulation"></a>

### Policy & regulation

Laws, regulators, courts, antitrust, privacy and digital policy. **74 items** · [full list →](industries/policy-regulation.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Own Your Phone](https://www.ownyourphone.org/) | Discussions | Link to ownyourphone.org | 1,789 pts · 512 comments | **2** <sub>Hacker News, Lobsters</sub> | 70 | [Hacker News](https://news.ycombinator.com/) |
| 2 | [Automattic/harper](https://github.com/Automattic/harper) | Repositories | Offline, privacy-first grammar checker. | 18.5k stars · +39 today | 1 | 30 | [GitHub trending](https://github.com/trending/rust?since=daily) |
| 3 | [European Union Hits Donald Trump Jr.’s Wedding Benefactor With…](https://www.propublica.org/article/kremlev-banned-european-union-sanctions) | Headlines | — | ProPublica · 17 Dec 19:50 | 1 | 25 | [Mastodon](https://mastodon.social/explore/links) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [Thames Water deliberately underinvested for years causing serious…](https://www.theguardian.com/business/2026/dec/17/thames-water-deliberately-underinvested-pollution-court-rules-ofwat) | Headlines | — | The Guardian · 17 Dec 12:44 | 1 | 20 | [Mastodon](https://mastodon.social/explore/links) |
| 5 | [Thomas Castellanos sues NCAA](https://bsky.app/profile/did:plc:qrz3lhbyuxbeilrc6nekdqme/feed/7aa1752cc557) | Topics | Texas Tech's quarterback wants a court order letting him play Miami in the playoff. | — | 1 | 16 | [Bluesky](https://bsky.app/) |
| 6 | [Privacy-Preserving Stream Joins](https://arxiv.org/abs/2612.29270) | Papers | A growing number of cloud applications process sensitive streaming data. | cs.DB · new | 1 | 15 | [arXiv](https://arxiv.org/) |
| 7 | [Zero-Budget Denoising for Optimizing Differentially Private…](https://arxiv.org/abs/2612.29134) | Papers | Private Evolution (PE) is an API-only framework for differentially private (DP) synthetic text (Lin et al… | cs.CR · new | 1 | 15 | [arXiv](https://arxiv.org/) |
| 8 | [Acquill Canadian Tax](https://github.com/Etchedy/acquill-canadian-tax) | MCP servers | Canadian tax research with citations: CRA guidance, federal tax law, court decisions, dated rates. | v0.4.0 · 18 Dec 05:12 | 1 | 15 | [MCP Registry](https://registry.modelcontextprotocol.io/) |
| 9 | [Meta’s massive AI data center is putting Congress’ new permitting…](https://www.theverge.com/ai-artificial-intelligence/1058774/meta-ai-data-center-baaja-permitting-law) | Headlines | To power Meta's planned data center in rural Louisiana, local utility Entergy wants to build seven new… | The Verge · 18 Dec 03:01 | 1 | 15 | [The Verge](https://www.theverge.com/rss/index.xml) |
| 10 | [Congress found a guy they’re madder at than Jensen Huang](https://www.theverge.com/policy/1058656/commerce-secretary-howard-lutnick-senate-hearing) | Headlines | Commerce Secretary Howard Lutnick confronted a skeptical - and often openly contemptuous - bipartisan panel… | The Verge · 17 Dec 22:56 | 1 | 15 | [The Verge](https://www.theverge.com/rss/index.xml) |

</details>

<sub>64 more in [Policy & regulation](industries/policy-regulation.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="ind-other"></a>

### Other

Items that no rule matched. They still count; nothing is dropped. **104 items** · [full list →](industries/other.md)

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Internet Friends](https://xkcd.com/3338/) | Discussions | Link to xkcd.com | 2,468 pts · 509 comments | **2** <sub>Hacker News, Lobsters</sub> | 73 | [Hacker News](https://news.ycombinator.com/) |
| 2 | [Vanishing Into a Meme Blog, Coming Out With a Career: My DEV Origin…](https://dev.to/devengers/vanishing-into-a-meme-blog-coming-out-with-a-career-my-dev-origin-story-lmf) | Posts | #devengers, #devjournal, #community | 56 reactions · 16 comments | 1 | 60 | [Dev.to](https://dev.to/top/day) |
| 3 | [.xxx](https://en.wikipedia.org/wiki/.xxx) | Most-read articles | — | 261.2k views | 1 | 60 | [Wikipedia](https://en.wikipedia.org/wiki/Special:TopViews) |

<details>
<summary>Show 7 more</summary>

| # | Item | Type | Why it matters | Key metric | Seen on | Score | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [Anna's Archive](https://en.wikipedia.org/wiki/Anna%27s_Archive) | Most-read articles | — | 229k views | 1 | 56 | [Wikipedia](https://en.wikipedia.org/wiki/Special:TopViews) |
| 5 | [Show HN: Kitten Red – compression ratios close to zlib -9, LZ4-like…](https://github.com/FedNazar/KittenRed) | Discussions | Link to github.com | 66 pts · 18 comments | 1 | 55 | [Hacker News](https://news.ycombinator.com/show) |
| 6 | [Bill C-22's passage is a generational mistake](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake) | Discussions | Link to openmedia.org | 1,424 pts · 395 comments | 1 | 54 | [Hacker News](https://news.ycombinator.com/) |
| 7 | [Ask HN: Google disabled my company's billing mail out of the blue](https://news.ycombinator.com/item?id=50936177) | Discussions | Discussion thread on HN | 682 pts · 267 comments | 1 | 52 | [Hacker News](https://news.ycombinator.com/) |
| 8 | [Introducing HTC, The Haskell Typechecker](https://artingh.com/posts/introducing-htc/index.html) | Posts | #haskell | 64 score · 0 comments | 1 | 52 | [Lobsters](https://lobste.rs/) |
| 9 | [Killing of JonBenét Ramsey](https://en.wikipedia.org/wiki/Killing_of_JonBen%C3%A9t_Ramsey) | Most-read articles | — | 199.7k views | 1 | 52 | [Wikipedia](https://en.wikipedia.org/wiki/Special:TopViews) |
| 10 | [komari-monitor/komari](https://github.com/komari-monitor/komari) | Repositories | A simple server monitor tool. | 7.7k stars · +32 today | 1 | 48 | [GitHub trending](https://github.com/trending/go?since=daily) |

</details>

<sub>94 more in [Other](industries/other.md).</sub>

<sub>[↑ Industry map](#map)</sub>

<a id="by-source"></a>

## By source

One line per source with its #1 item. The full lists are in [today's archive file](archive/2026/12/2026-12-18.md). Click a group to open it.

<a id="src-github"></a>

<details>
<summary><b>GitHub</b> · 78 items from 8/8 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [GitHub trending · today](https://github.com/trending?since=daily) | 11 | [openai/plugins](https://github.com/openai/plugins) | 11.6k stars · +1,248 today |
| [GitHub trending · Python](https://github.com/trending/python?since=daily) | 9 | [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) | 6.2k stars · +265 today |
| [GitHub trending · TypeScript](https://github.com/trending/typescript?since=daily) | 10 | [clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev) | 165.6k stars · +322 today |
| [GitHub trending · Rust](https://github.com/trending/rust?since=daily) | 10 | [danieldaeschle/rusty-teams](https://github.com/danieldaeschle/rusty-teams) | 3.1k stars · +670 today |
| [GitHub trending · Go](https://github.com/trending/go?since=daily) | 10 | [gofiber/fiber](https://github.com/gofiber/fiber) | 41k stars · +385 today |
| [GitHub · young repos tagged robotics](https://github.com/topics/robotics) | 10 | [KingKongRobotics/jumper](https://github.com/KingKongRobotics/jumper) | 3.4k stars · created 28 Sep |
| [GitHub · young repos tagged bioinformatics](https://github.com/topics/bioinformatics) | 10 | [heise3/ExtremaRank](https://github.com/heise3/ExtremaRank) | 264 stars · created 3 Oct |
| [GitHub · young repos tagged fintech](https://github.com/topics/fintech) | 8 | [LosaLosSantos/aurelio-finance](https://github.com/LosaLosSantos/aurelio-finance) | 331 stars · created 6 Oct |

</details>

<a id="src-hn"></a>

<details>
<summary><b>Hacker News</b> · 38 items from 3/3 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [Hacker News · front page](https://news.ycombinator.com/) | 20 | [Internet Friends](https://xkcd.com/3338/) | 2,468 pts · 509 comments |
| [Hacker News · Show HN (last 24 h)](https://news.ycombinator.com/show) | 10 | [Show HN: Kitten Red – compression ratios close to zlib -9, LZ4-like…](https://github.com/FedNazar/KittenRed) | 66 pts · 18 comments |
| [Hacker News · Ask HN (last 24 h)](https://news.ycombinator.com/ask) | 8 | [Tell HN: Opus5.5 safeguards trigger when asking about Huawei GPU…](https://news.ycombinator.com/item?id=50933107) | 730 pts · 335 comments |

</details>

<a id="src-ai"></a>

<details>
<summary><b>Models & labs</b> · 65 items from 8/8 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [Hugging Face · trending models](https://huggingface.co/models?sort=trending) | 15 | [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | 3,671 likes · 66.8k dl/30d |
| [OpenRouter · newest models](https://openrouter.ai/models) | 10 | [Mistral: Mistral 5 Flash](https://openrouter.ai/mistralai/mistral-5-flash) | $0.084 in / $0.24 out per 1M · 1M ctx |
| [Hugging Face · trending Spaces](https://huggingface.co/spaces?sort=trending) | 12 | [harness-hub/harness-leaderboard](https://huggingface.co/spaces/harness-hub/harness-leaderboard) | 899 likes |
| [Hugging Face · trending datasets](https://huggingface.co/datasets?sort=trending) | 12 | [Vyber07/cyber-security](https://huggingface.co/datasets/Vyber07/cyber-security) | 3,576 likes · 166.4k dl/30d |
| [OpenAI News](https://openai.com/news/rss.xml) | 4 | [Global post-election report](https://openai.com/index/global-post-election-report) | OpenAI News · 17 Dec 18:00 |
| [Google AI blog](https://blog.google/technology/ai/rss/) | 4 | [Introducing EmbeddingGemma for Biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/) | Google AI blog · 17 Dec 18:00 |
| [Google DeepMind blog](https://deepmind.google/blog/rss.xml) | 4 | [Pushing the frontier of natural conversations with Gemini Live 1 and…](https://deepmind.google/blog/introducing-gemini-live-duplex-1-and-gemini-live-1/) | Google DeepMind blog · 16 Dec 21:03 |
| [Hugging Face blog](https://huggingface.co/blog/feed.xml) | 4 | [Arabic ASR with NVIDIA Nemotron 3.5 Transcribe: Why the Prompt…](https://huggingface.co/blog/nvidia/nemotron-transcribe-arabic-prompts) | Hugging Face blog · 18 Dec 06:00 |

</details>

<a id="src-labs"></a>

<details>
<summary><b>AI labs & big players</b> · 253 items from 27/28 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [Anthropic · newsroom (public sitemap)](https://www.anthropic.com/news) | 8 | [Disrupting a deceptive recruitment operation](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia) | Anthropic · 16 Dec 17:34 |
| [Google · Gemini blog](https://blog.google/products/gemini/rss/) | 5 | [A new fund to help scientists validate AI-generated ideas](https://blog.google/company-news/outreach-and-initiatives/google-org/research-activation-fund/) | Google · 17 Dec 18:00 |
| [Microsoft Source · AI](https://news.microsoft.com/source/topics/ai/feed/) | 0 | — | nothing in the window today |
| [NVIDIA blog](https://blogs.nvidia.com/feed/) | 5 | [Into the Omniverse: How Developers Turn Ideas Into Simulations With…](https://blogs.nvidia.com/blog/developers-simulation-frontier-ai-agents/) | NVIDIA blog · 17 Dec 18:00 |
| [AWS Machine Learning blog](https://aws.amazon.com/blogs/machine-learning/feed/) | 5 | [Build and refine dashboards through conversation in AWS Quick](https://aws.amazon.com/blogs/machine-learning/build-and-refine-dashboards-through-conversation-in-aws-quick/) | AWS Machine Learning blog · 17 Dec 22:02 |
| [Apple Machine Learning Research](https://machinelearning.apple.com/rss.xml) | 5 | [Where Taste Meets Intent: Relevance-Gated Personalization for Apple…](https://machinelearning.apple.com/research/relevance-gated-personalization) | Apple Machine Learning Research · 17 Dec 01:00 |
| [OpenRouter · models added by the big labs (last 60 days)](https://openrouter.ai/models) | 29 | [Mistral: Mistral 5 Flash](https://openrouter.ai/mistralai/mistral-5-flash) | $0.084 in / $0.24 out per 1M · 1M ctx |
| [Hugging Face · newest open-weight models from the big labs (last 30 days)](https://huggingface.co/models?sort=created) | 34 | [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) | 1,000 likes · 0 dl/30d |
| [GitHub releases · AI lab SDKs and tools (last 14 days)](https://github.com/) | 24 | [ml-explore/mlx v0.33.0](https://github.com/ml-explore/mlx/releases/tag/v0.33.0) | v0.33.0 · 18 Dec 06:59 |
| [LMArena · text leaderboard](https://lmarena.ai/leaderboard/text) | 15 | [GPT-6.3 Astra (Max)](https://lmarena.ai/leaderboard) | rating 1546 · 2,096 votes |
| [Google News · Anthropic](https://news.google.com/search?q=%22Anthropic%22+OR+%22Claude+AI%22&hl=en-US&gl=US&ceid=US%3Aen) | skipped | — | HTTP 429 (rate limited) |
| [Google News · OpenAI](https://news.google.com/search?q=%22OpenAI%22&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [Is ChatGPT Safe? What OpenAI Keeps and Who Can Read It](https://news.google.com/rss/articles/CBMiXEFVX3lxTE5xdldWdkFVaTd4VTgxSHhIbVNHYmtWcHlJTmdqRnFtREVoa0NaU0NpNHVNZDQ0Z3RWaWhKTG1qUlJ5MXp4blJQVHB0cFBkYTNxSk9IYUNXcTNDQkox?oc=5) | Digital Boom · 18 Dec 07:22 |
| [Google News · Google DeepMind & Gemini](https://news.google.com/search?q=%22Google+DeepMind%22+OR+%22Gemini%22+Google+AI&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [Google Pushed Gemini to Children Despite Internal Safety Warnings](https://news.google.com/rss/articles/CBMiugFBVV95cUxQRUlzZ256Z2dsT25IZE5SX1J4M1h3b3Zza1ozaGtZS3k3RFZNWHJOSVhhbEJHQWZJcFc0M1EycW5PRW52U1lXT3J2S3ZYS091d2xfR29kenhrVzRWMDJCVk9pTkVNU0VfdzI0TUJJLV9iRHRtTC1ZOFlFS2V0ZzRTV3VVLVdaTWMyWnNQc2d3TjFrYmdiaUhJeWlVOFM4MXFaaE9xTWRUZUpZNUs1TGtmZmFoYWlhMThvMmfSAb8BQVVfeXFMTmdkSXplY1RPXzlaUHhQNUdCUGVwODhSWThjb0ZtQllGU2ViUVltM1VZSG9WSjRUeHUtMTJkUmZOS3p5V2sxemZNSXN2SGJmaXFaZnUybEZXSWlyTzliQ1JDbHJKVGxlTFFtUkJhRVoyWTNOUGxTcU9YQzlOZVRmVzBYaDEzUFE4NVNPZUZHNGpsajdTdFlQYXJHMmp6bVhTTEV2SldkZkFvdm5zR05uU0RTQUJxM2NQaTV5ZUdoUjg?oc=5) | Tasnim · 18 Dec 07:47 |
| [Google News · Meta AI](https://news.google.com/search?q=%22Meta+AI%22+OR+%22Meta+Superintelligence%22+OR+%22Llama%22+Meta&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [Diego Lopes’ Brief Run As No. 1 Lightweight Contender Ends After…](https://news.google.com/rss/articles/CBMixwFBVV95cUxNTDRNZWgwQTFYX1Qxc3l4LVVRVjRDZGVyeWwyU0t3cEtfUHFhY1RJcXo3clY0azJXQzVUZGE3YUJNVkR4dlI0UVhiaDRONFRaNG5qM0VnNXpMZkc4SHdNSFVyWlNTTFpTNWpCOVlIY0VkcXloWGFBN1d4VmFDOFg0VWdaWU5uaVE1NU84al9MSnBGNFlNaGgyaUI4NE14eTgzZ0dYcWZLaV8xZlI0ai1IN1ZublJfeDRCcWlRdFluQXkyNVkzWk1r?oc=5) | NDTV Sports · 18 Dec 06:23 |
| [Google News · Microsoft AI](https://news.google.com/search?q=%22Microsoft+AI%22+OR+%22Microsoft+Copilot%22&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [Microsoft AI scanner finds a use-after-free flaw in Linux ksmbd](https://news.google.com/rss/articles/CBMitwFBVV95cUxPOGtoQjZ0eWIxMHZUeVpSODdXTUtOWEUyVDk0LTVtc0FReERkenBaUXZWSFFxdGplelVZZWNUNkJHQTFHVTVJQ3pyNFpZdkJkSFVNNE5kc0NNLUFreWtFSG1YWFNFbXlteExraVZWU2xnWEZUUUFTeXB1ZVlCcXRoNlV3cmlXVkVsTE5GVFBJRkUtRFlqdWpQUzRnOHRNNkJKeTROZlR3UURINTVQaG1JU0xzRDBBYzg?oc=5) | MLQ.ai · 17 Dec 22:20 |
| [Google News · xAI](https://news.google.com/search?q=%22xAI%22+Musk+AI&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [Musk, SpaceX sued over claims Grok’s advice pushed a man into…](https://news.google.com/rss/articles/CBMitwFBVV95cUxPRExVb21ha1p4T0UyeU1vaFU5M1Y1a0t1NV8zT05SNnVzUDFqSEZxZUJWRE1rSE9pc0dYbGhxcGdvaVBBYVpXNUVaZDhheEVVcEFRYTNaSmY4UnVST25UN2FsM200LTdRWVp4NGFRVGFnS0J4U01zemk0QnBJTHJOQTFUQ0dfNTZhRjJMYjMya29TbTFacDdSVU9aUjJELXFrME5MTG1zTnhCODNydVNYT3JUYXNxbFU?oc=5) | Cyprus Mail · 18 Dec 07:07 |
| [Google News · Mistral AI](https://news.google.com/search?q=%22Mistral+AI%22&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [Mistral AI Unveils Nano and Flash 5 Models to Challenge China’s…](https://news.google.com/rss/articles/CBMiwAFBVV95cUxOam9pR2xjVk4yeEh0UmRZNTNVYTlJSUxJRF9VV0s5amxpSmxIQ0FPNzBWSHppUExtN0hqaUVwdTk2MzcyNElUWmEwNDlQbXZBVU5fSUZJUzRYNFd3LWJmb0VtZ0IxWl9vcXZFWGNnakxEUTdoUlI4dUVQOUE4SDlmTWhWMjh0T2Rndi0wamlTU2NscUYtT04teDMtUG5LQm5WVjNXZVdQNzlTVE9uX3JNWVZub0w1RHVkWEJNZVJiVU8?oc=5) | CXO Digitalpulse · 18 Dec 07:30 |
| [Google News · Cohere](https://news.google.com/search?q=%22Cohere%22+AI&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [Cohere’s Parse 5.1 pitch: 1,000 pages for $1](https://news.google.com/rss/articles/CBMiQkFVX3lxTE1HaDZvdG84TXB2Q3MwUXd2MmFWZlh1QTVKVmZvV0J1MkF6VDhXeGptWDBwQkhRU1pZODlONmVQMzlUZw?oc=5) | Digg · 17 Dec 15:34 |
| [Google News · NVIDIA](https://news.google.com/search?q=Nvidia+AI&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [Lutnick shifts blame over Nvidia AI chip sales in combative hearing](https://news.google.com/rss/articles/CBMiowFBVV95cUxQTzlvSUlSQXhEM3g4MGVGSjE2Nnh1dEk5LUN3aDZ0bThfblRJMlhKTnF4TFBvb3RMZ29lekdkSzRzMUZscjZxM25xT0JtaDh5QjVLLVFvYU1xMmtiRVRBQmk4QUZmMzFQTVQ0T0ZBMnNKTF9zMGNMbXRkS0NJYkJmeS12blVQNTdEcFRDNlVaMzlaZk1GSndJVWV3NTE1aFpIa0E0?oc=5) | TMJ4 News · 18 Dec 07:36 |
| [Google News · Amazon & AWS](https://news.google.com/search?q=%22Amazon%22+AI+%28Bedrock+OR+Nova+OR+AWS%29&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [Government of Uttar Pradesh and AWS sign MoU to advance AI and cloud…](https://news.google.com/rss/articles/CBMiwgFBVV95cUxOMmdhbEc4eHlxeGdCRXROdkx0dlpEY1h3S3pseVhrSUhYTW5CU0liczJ2Mml5WmR6TlVnamF1TkI5Wl9GUmRTY0lJcFNvWDN2Vk9QbVJYLUZnQzZvUGE3YzFoUHpnRHRaODZoVzd3bjZRel83VTJpTWE0WEc1alVqVHAyMXQyMGNPU2lHdXJ2NElTLXlKSjRyU25Sa0VVOE56ZXlHd25UZWRuS3dMTEo5UEhkMkFVX0JPLVdicDU0V1VKdw?oc=5) | About Amazon India · 18 Dec 06:05 |
| [Google News · Apple](https://news.google.com/search?q=%22Apple+Intelligence%22+OR+%22Apple+AI%22&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [Settlement Deadlines Dec. 18–21: Apple $250M Closes Monday](https://news.google.com/rss/articles/CBMisgFBVV95cUxPU00zRVpCNWUweEFXMl90SzkzY3BiWGpsRkpvQk1ieTNKeXJ0d2RyXzVyaUZIOGlYU0RQVEM5RXlkaVZTbnUwdjhjSjZuQlR2ZGhFcGpqZFE2b3VhVVVaaWJpTVVjQ3loMXlGRTVybWdiM0J1T1BaRUdSY0Jzci1LSVdKdzFQb3Q2NzJLMWtPZmFEdldSZ2I0TGhfSTFoOHdLRGJkTGhzNjJJNFM5NV9FR213?oc=5) | openclassactions.com · 18 Dec 06:48 |
| [Google News · DeepSeek](https://news.google.com/search?q=DeepSeek&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [US commerce chief says trade team spared CXMT, DeepSeek from US curbs](https://news.google.com/rss/articles/CBMiwgFBVV95cUxNRjhqV1FDTjF2Sl9XdFRYaHY2WVpld3RnSE0ybkcwOU1UR1VuWVlIaHFJc0tYUFdmempoNmlzT291VFkzNFVXMElQNnI2WTdLa0VaaE9Oa2Rsc3dKbkgxZjlrLUxEMm5Ud3dZNG1NaGl0bDlLeDVhdTdiTzlzckhYTElmeDFvdGRPVWgwTjNGSlNKV1FMLThvYWhydC1pWE5OQ1AxWmxMSHdVY3BLMXN1S3FYaC1ad2dFTjhNSU9MRlRSQdIBwgFBVV95cUxOaGJfQk1OR2EzYlJwblNfV2RyMzNoQWNiUjBJbXZhMTBmWXlyV1Z1XzROX3AtbkQ5WVlvSXVZbzFuR0NpSmNYLVUyUWNySTZJa3hPU2ctVklRRWNnM0gtWmtXd01qS0h5djFHbG00ak44Ui00dnhja2NZZkIzb05PRkx2QUFxbW8wOUVBX0lEaDVDNHg4enJmN2lGZkp2M1p6UHZhOUxVRlFvdWQtNEhvbE5vVFdZMEdQcXRvOHFuVzNQUQ?oc=5) | South China Morning Post · 18 Dec 07:00 |
| [Google News · Qwen & Alibaba](https://news.google.com/search?q=Qwen+OR+%22Alibaba%22+AI+model&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [Mistral 5 is Europe’s Answer to DeepSeek, Qwen, and Kimi](https://news.google.com/rss/articles/CBMilgFBVV95cUxOYjhJa0FrOXZwbG1jVVNtcHk1WVpBa0Y2VnBrdkFxSmNmUmtDTklWbmlRUE9YUHhIWEVxVnV1ank2R3g0c2UwdHpScDN0NEtCSTBid3A2U0hBdHhaZ0Y0Y2h4VWdTeGxHT2xPa3lCNktMazk5MUhyREttRE1nQ1A2TzdraVIwSzRFVHZhWjEybW45bDNuRHc?oc=5) | Analytics India Magazine · 18 Dec 06:30 |
| [Google News · Moonshot AI (Kimi)](https://news.google.com/search?q=%22Moonshot+AI%22+OR+Kimi+AI&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [Mistral 5 is Europe’s Answer to DeepSeek, Qwen, and Kimi](https://news.google.com/rss/articles/CBMilgFBVV95cUxOYjhJa0FrOXZwbG1jVVNtcHk1WVpBa0Y2VnBrdkFxSmNmUmtDTklWbmlRUE9YUHhIWEVxVnV1ank2R3g0c2UwdHpScDN0NEtCSTBid3A2U0hBdHhaZ0Y0Y2h4VWdTeGxHT2xPa3lCNktMazk5MUhyREttRE1nQ1A2TzdraVIwSzRFVHZhWjEybW45bDNuRHc?oc=5) | Analytics India Magazine · 18 Dec 06:30 |
| [Google News · Zhipu (Z.ai, GLM)](https://news.google.com/search?q=Zhipu+OR+%22Z.ai%22+GLM&hl=en-US&gl=US&ceid=US%3Aen) | 4 | [Mistral 5 vs GLM-5.5: GLM-5.4 Is the Real Comparison](https://news.google.com/rss/articles/CBMiYEFVX3lxTE41YXNmMTFjLURrYVFnblJWQk9KVHJiU3pNZzk5azl3ME1HUXJJUGthcXpNNC1pMGt5dXRUZHlMX29ud2xXU1NtRzd6TTdsUnFabXJ1OHphbEhRV1N1bWEzbQ?oc=5) | OrcaRouter · 18 Dec 02:02 |
| [Google News · Perplexity](https://news.google.com/search?q=%22Perplexity+AI%22+OR+%22Perplexity%22+Comet&hl=en-US&gl=US&ceid=US%3Aen) | 2 | [Perplexity Launches AI Model For Developers: AI Coding Agent With…](https://news.google.com/rss/articles/CBMi7AFBVV95cUxOcVhEbk16SU5Yc29PUEkwLXo4V2lLNnhzd3NvV1Z0QWptamp5dWQ1V2h0V2RidnJDOURTdk93c25pallkcEFjV2J4X18xU0NRSVh5b0RJTWtOeHlEd00tb0xYbDhGNzJLVDd6T0ViakZhY0UzcE1FSDJYdXlIUHRhUzNtSmMtQnF0TzlXRVI1WnFxMmU5djZjNFRuTzVBZ1FiQlQ0azBYUTMzTzluSXBBSWhFYW9hWE43RFVxbTZPbzhObmx1SWtVc0E2SkV3YTR0emhmbTZTZnBuRm1PcUNEUDVlZTNFWVA1OV9TStIB8gFBVV95cUxQeEhmTnJ4dWEtTjl2SnZJbTZIaFZyV1ZYbFFUeUM0MHR6VTEza0luOURFV01HdXQ1SG5nLXBKQ3ktZGdGS3o0NlFXNmFVQ182UV9OYU14VmFFX2VzTmtNdEQwSXVzOWlUeWhZY2s5aV83QXFKWmFvQUVmMHhXejEtZEVsb3RleFNUNTRCeTJIWkN4MjhFYkJhQ012bnVDMlhYUFItSHhhOFFRNkJITzBxNktsaGljeHNHbTFMeTAyME9SVnY4VENiTHcteEJsUmY3NkpuNGtwZFBiMzItVTZteXRXd3hLaVRVNV9aOTNYdnJZUQ?oc=5) | Free Press Journal · 18 Dec 04:48 |
| [Google News · Hugging Face](https://news.google.com/search?q=%22Hugging+Face%22&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [NVIDIA Plans to Retain Server Ownership and Share Revenue as It…](https://news.google.com/rss/articles/CBMiigFBVV95cUxPT0Nzd3ZaUHM2YmhIeURGZDB2NmZLVWpjVTVFRmc4NkFLRk9hcF9Ec3I5SXNSRkZFQXNnYllYbVlIOVIzUDJwWW1JempaTnZyYVhkWkdQN242SzFDVXhWTDFqVjJlMzRmaU1CWjJSa1lrdkpVWm40eVVpWm1wQVNTTHpFX3kyQVlmTVE?oc=5) | www.tmgm.com · 18 Dec 06:12 |
| [Google News · Stability AI](https://news.google.com/search?q=%22Stability+AI%22&hl=en-US&gl=US&ceid=US%3Aen) | 5 | [Stability AI Signature Models Blend Up to 14 Custom Models at Once](https://news.google.com/rss/articles/CBMihwFBVV95cUxQNFBRb2xabDdJajlyRTZrcDRqc196RFBzZFQ2YjVvTTFqaW9WZFlqLUp5emJMYWJUeUxOYWlqZDBDZUdCVDlXQlNiRWJxSHl3NlFTdXhERlJFd3lGZjVVVk12RGJvUkVUOWVmbzcyWWFkUVh0UmtEX3hfVTVQR2lGdEc5LXM3UUU?oc=5) | Technobezz · 17 Dec 19:27 |

</details>

<a id="src-media"></a>

<details>
<summary><b>AI media</b> · 93 items from 9/9 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [Hugging Face · trending video, image and audio models](https://huggingface.co/models?sort=trending) | 30 | [Wan-AI/Wan2.2-TI2V-5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) | 1,218 likes · 21.1k dl/30d |
| [LMArena · text-to-video leaderboard](https://lmarena.ai/leaderboard/text-to-video) | 10 | [Muse Video 2](https://lmarena.ai/leaderboard) | rating 1595 · 1,285 votes |
| [LMArena · text-to-image leaderboard](https://lmarena.ai/leaderboard/text-to-image) | 10 | [GPT-Image-2.5 Sunburst](https://lmarena.ai/leaderboard) | rating 1428 · 106,442 votes |
| [ElevenLabs blog](https://elevenlabs.io/blog/rss.xml) | 5 | [Introducing Eleven Lipsync, our first lip sync model](https://elevenlabs.io/blog/eleven-lipsync) | ElevenLabs blog · 17 Dec 18:00 |
| [Google News · AI media (Sora, Veo, Runway)](https://news.google.com/search?q=Sora+OpenAI+video+OR+%22Google+Veo%22+OR+%22Runway%22+AI+video&hl=en-US&gl=US&ceid=US%3Aen) | 3 | [Kuaishou’s Kling hits 45-second AI video, six days after Alibaba](https://news.google.com/rss/articles/CBMioAFBVV95cUxQaDdVclNKZy1oVnJUeTFCd0ZBcHNMTHktWmdqOWlkZEdPdUR2WVZLSkk4anRFc3Q4cDB1VmxlNHhsZUUyWE1Tc25JSFJmWk9CdS03UW5MZWtmOGR4QkgyUi01bzFzUHFwMmVobWRwTFJQYTZuRDA0a3dha2lhd1VWUEV0MlF6YWJFV3BYSzlFdjhEVzJ4UVhpX1dvelZGU2JH?oc=5) | TheStreet · 17 Dec 02:17 |
| [Google News · AI media (Luma, Pika, Kling)](https://news.google.com/search?q=%22Luma+AI%22+OR+%22Pika%22+AI+video+OR+%22Kling%22+AI&hl=en-US&gl=US&ceid=US%3Aen) | 7 | [10 Best AI Text-to-Video Generators for Beginners 2026](https://news.google.com/rss/articles/CBMilAFBVV95cUxQblhoUHVDMlJjRlA3MTFDRXJkZ0V3QmtTRmZCQ1Z4bTE0VnB5NHh4Y2Ria3lkaWtWTmpMWHRvVHk2UzlOTlVlWDNxRG42VzREMVhKSE9adjJ5cHJHOGdVdklrWU5KbG5oM2V4VG9uLW1MdlA3ODlPNU1qdXU0XzRQUXlNRFd4bXhkTS1QWmtkd1lnZjdy?oc=5) | openPR.com · 17 Dec 17:35 |
| [Google News · AI media (Hailuo, Higgsfield, Midjourney)](https://news.google.com/search?q=Hailuo+OR+MiniMax+video+OR+Higgsfield+OR+Midjourney&hl=en-US&gl=US&ceid=US%3Aen) | 10 | [NemoChonk Flash vs MiniMax M4: 40.4 vs a Measured 47](https://news.google.com/rss/articles/CBMihAFBVV95cUxPbnkwdDhHLWZQS0FBb2c2aGx5a3dmb3NsMWQwZ0lMYjJJdFhJRHFwQWxER0dxTVdEXzlYbTlmaXBjaWczTkQ3UWRGaWlTWGItRmVHWVlrVXZaa0YwRGwwTThfMGQyaEpUV256S2pHazhqZDZuSUdoRmdtSnFOcTdhWmZrRnE?oc=5) | OrcaRouter · 17 Dec 18:47 |
| [Google News · AI media (FLUX, ElevenLabs, Suno)](https://news.google.com/search?q=%22Black+Forest+Labs%22+OR+FLUX+image+model+OR+ElevenLabs+OR+Suno&hl=en-US&gl=US&ceid=US%3Aen) | 8 | [7 Powerful AI Image Generators to Use Instead of Canva in 2027](https://news.google.com/rss/articles/CBMiuwFBVV95cUxORWx4RDBYZEc0R1hIaTJlY29aVjNWQnhWZm85cElsdkd4eXNwQzk3UEJ1XzJiTTNSRFBPTlZtMzNZbmphN1FWX0lmMGFwUFpIY2JRMUl1RnNKVmlhbUpQbFIzbVpzNGNVancwTHI1WHp2anlSZVk1bTJlMFZyMkhrSm56NVQtVXA1bkNwWG5FbWpfdHVDYkc4M1JQOHBjM1Nma2RfWS0wN0hsWWpGSF82Z0ZubzdzX2ZDUWRr0gHIAUFVX3lxTE9SOE1jaWxBcDN1T1pXVml2dXVYdF9qMHphRGdXa3A2cUJhMzBoY3NvWEs4NF9WU1VieWFhUXU1dnppNkdZcjdhdnZmcEstQVo0VDRjQ05VRm95Z1o0MFpmVUx0RUJOX040ejRhcW91ODBPU0tzVnRnbmdXb2IyUUNlMjJZTjdJMVNDQlozc0RVamtNTmxJTExrMnVnNktsTy02ZzFUb0xKbTMwMHpTUVBESUxybnl6M0ZiYzEwN0h4YV9zRUpFV2Rh?oc=5) | Analytics Insight · 17 Dec 22:30 |
| [Google News · AI media (Udio, HeyGen, Synthesia)](https://news.google.com/search?q=Udio+OR+HeyGen+OR+Synthesia+OR+%22Nano+Banana%22&hl=en-US&gl=US&ceid=US%3Aen) | 10 | [7 Powerful AI Image Generators to Use Instead of Canva in 2027](https://news.google.com/rss/articles/CBMiuwFBVV95cUxORWx4RDBYZEc0R1hIaTJlY29aVjNWQnhWZm85cElsdkd4eXNwQzk3UEJ1XzJiTTNSRFBPTlZtMzNZbmphN1FWX0lmMGFwUFpIY2JRMUl1RnNKVmlhbUpQbFIzbVpzNGNVancwTHI1WHp2anlSZVk1bTJlMFZyMkhrSm56NVQtVXA1bkNwWG5FbWpfdHVDYkc4M1JQOHBjM1Nma2RfWS0wN0hsWWpGSF82Z0ZubzdzX2ZDUWRr0gHIAUFVX3lxTE9SOE1jaWxBcDN1T1pXVml2dXVYdF9qMHphRGdXa3A2cUJhMzBoY3NvWEs4NF9WU1VieWFhUXU1dnppNkdZcjdhdnZmcEstQVo0VDRjQ05VRm95Z1o0MFpmVUx0RUJOX040ejRhcW91ODBPU0tzVnRnbmdXb2IyUUNlMjJZTjdJMVNDQlozc0RVamtNTmxJTExrMnVnNktsTy02ZzFUb0xKbTMwMHpTUVBESUxybnl6M0ZiYzEwN0h4YV9zRUpFV2Rh?oc=5) | Analytics Insight · 17 Dec 22:30 |

</details>

<a id="src-ainews"></a>

<details>
<summary><b>AI news & newsletters</b> · 39 items from 10/10 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [The Decoder](https://the-decoder.com/feed/) | 6 | [Claude's new Quick Write feature lets you dictate into almost any…](https://the-decoder.com/claudes-new-quick-write-feature-lets-you-dictate-into-almost-any-desktop-app/) | The Decoder · 17 Dec 21:02 |
| [TechCrunch · AI](https://techcrunch.com/category/artificial-intelligence/feed/) | 6 | [Thinking Machines launches its real-time AI model in limited…](https://techcrunch.com/2026/12/17/thinking-machines-launches-its-real-time-ai-model-in-limited-preview-about-seven-months-after-first-showing-it/) | TechCrunch · 18 Dec 02:32 |
| [MIT Technology Review · AI](https://www.technologyreview.com/topic/artificial-intelligence/feed) | 6 | [These 10 charts show what changed in AI in 2026](https://www.technologyreview.com/2026/12/17/1153367/charts-ai-2026/) | MIT Technology Review · 17 Dec 10:40 |
| [Import AI](https://importai.substack.com/feed) | 0 | — | nothing in the window today |
| [Latent Space](https://www.latent.space/feed) | 6 | [\[AINews\] Claude Conjectures — up to $100M to test hypotheses from…](https://latent.space/p/ainews-claude-conjectures/) | Latent Space · 18 Dec 04:39 |
| [Ben's Bites](https://www.bensbites.com/feed) | 2 | [Computers and feet](https://www.bensbites.com/p/computers-and-feet) | Ben's Bites · 15 Dec 15:19 |
| [Last Week in AI](https://lastweekin.ai/feed) | 0 | — | nothing in the window today |
| [TLDR AI](https://tldr.tech/api/rss/ai) | 4 | [Gemini Titanium , Muse Video 2 , Jev 1.16 ](https://tldr.tech/ai/2026-12-17) | TLDR AI · 17 Dec 01:00 |
| [The Rundown AI](https://www.therundown.ai/feed) | 6 | [Four states sue AI labs over safety risks](https://www.therundown.ai/articles/four-states-sue-ai-labs-over-safety-risks) | The Rundown AI · 17 Dec 12:00 |
| [Interconnects](https://www.interconnects.ai/feed) | 3 | [Can you trust Hugging Face downloads as a metric of success?](https://www.interconnects.ai/p/can-you-trust-hugging-face-downloads) | Interconnects · 15 Dec 13:02 |

</details>

<a id="src-research"></a>

<details>
<summary><b>Papers & preprints</b> · 76 items from 3/3 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [Hugging Face · daily papers](https://huggingface.co/papers) | 15 | [COOK-E: Beyond Solo Tasks, Towards Human-Robot Collaboration in…](https://huggingface.co/papers/2612.27404) | 36 upvotes |
| [arXiv · newest by category](https://arxiv.org/) | 45 | [Accelerating Video World Models at the Edge via Defect-Adaptive…](https://arxiv.org/abs/2612.29444) | cs.CV · new |
| [bioRxiv and medRxiv · newest preprints](https://www.biorxiv.org/) | 16 | [XSoma3D a large scale neuronal dataset revealing cross species…](https://doi.org/10.64898/2026.12.14.773853) | bioRxiv · neuroscience · new |

</details>

<a id="src-mcp"></a>

<details>
<summary><b>MCP registries</b> · 12 items from 1/2 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [MCP Registry · new and updated servers (24 h)](https://registry.modelcontextprotocol.io/) | 12 | [com.cognivators/mcp-safeguard](https://github.com/SyedAnas01/mcp-safeguard) | v0.12.0 · 18 Dec 07:05 |
| [Smithery · most-used MCP servers](https://smithery.ai/) | skipped | — | network error ([SSL: UNEXPECTED_EOF_WHILE_READING] EOF… |

</details>

<a id="src-packages"></a>

<details>
<summary><b>Packages & releases</b> · 110 items from 6/6 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [GitHub releases · major projects (last 72 h)](https://github.com/) | 25 | [ollama/ollama v0.40.24](https://github.com/ollama/ollama/releases/tag/v0.40.24) | v0.40.24 · 18 Dec 07:35 |
| [npm · top packages for MCP, AI agents and LLMs](https://www.npmjs.com/) | 20 | [@modelcontextprotocol/sdk](https://www.npmjs.com/package/@modelcontextprotocol/sdk) | 103.3M dl/week |
| [PyPI · latest releases of key AI and Python packages](https://pypi.org/) | 14 | [litellm](https://pypi.org/project/litellm/) | 32.2M dl/week |
| [crates.io · most downloaded recently](https://crates.io/) | 24 | [syn](https://crates.io/crates/syn) | 1.1B dl/90d |
| [jsDelivr · top npm packages by CDN hits this week](https://www.jsdelivr.com/statistics) | 15 | [swiper](https://www.jsdelivr.com/package/npm/swiper) | 4.5B hits/week |
| [Docker Hub · official images updated in the last 48 h](https://hub.docker.com/search?badges=official) | 12 | [memcached](https://hub.docker.com/_/memcached) | 13.5B pulls |

</details>

<a id="src-security"></a>

<details>
<summary><b>Vulnerabilities</b> · 43 items from 3/3 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [CISA KEV · known exploited vulnerabilities (last 14 days)](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) | 20 | [CVE-2026-151754](https://nvd.nist.gov/vuln/detail/CVE-2026-151754) | CVSS not scored · exploited |
| [NVD · critical CVEs published in the last 48 h](https://nvd.nist.gov/vuln/search) | 15 | [CVE-2026-154632](https://nvd.nist.gov/vuln/detail/CVE-2026-154632) | CVSS 9.9 |
| [ENISA EUVD · latest vulnerabilities](https://euvd.enisa.europa.eu/) | 8 | [EUVD-2026-159621](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-159621) | CVSS 8.6 |

</details>

<a id="src-econ"></a>

<details>
<summary><b>Markets & economy</b> · 158 items from 23/23 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [FRED · US markets and rates (St. Louis Fed)](https://fred.stlouisfed.org/) | 6 | [S&P 500](https://fred.stlouisfed.org/series/SP500) | 6974.08 (2026-12-16) |
| [ECB · euro reference rate (USD)](https://data.ecb.europa.eu/data/datasets/EXR) | 1 | [EUR/USD (ECB reference rate)](https://data.ecb.europa.eu/data/datasets/EXR) | 1.0711 (2026-12-17) |
| [CNBC · top news](https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=100003114) | 8 | [Nasdaq-100 futures slide, dragged lower by Micron’s post-earnings…](https://www.cnbc.com/2026/12/17/stock-market-today-live-updates.html) | CNBC · 18 Dec 07:51 |
| [CNBC · markets](https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=20910258) | 5 | [Japan raises rates to fresh 31-year high as core inflation surges to…](https://www.cnbc.com/2026/12/18/japan-november-inflation-boj-rates.html) | CNBC · 18 Dec 04:58 |
| [CNBC · technology](https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=19854910) | 8 | [CD sales are surging — here's why Gen Z are driving a physical music…](https://www.cnbc.com/2026/12/18/cd-sales-us-physical-music-revival.html) | CNBC · 18 Dec 07:00 |
| [MarketWatch · top stories](https://feeds.content.dowjones.io/public/rss/mw_topstories) | 8 | [Nike tests Wall Street’s patience with a turnaround that’s taking…](https://www.marketwatch.com/story/nikes-earnings-test-wall-streets-patience-with-a-turnaround-thats-taking-years-to-manifest-3f13347a?mod=mw_rss_topstories) | MarketWatch · 18 Dec 03:46 |
| [Bloomberg · markets](https://feeds.bloomberg.com/markets/news.rss) | 8 | [Sara Duterte Ouster Blows Philippine 2028 Presidential Race Wide Open](https://www.bloomberg.com/news/articles/2026-12-18/sara-duterte-ouster-marcos-philippine-2028-presidential-race) | Bloomberg · 18 Dec 07:21 |
| [Bloomberg · technology](https://feeds.bloomberg.com/technology/news.rss) | 8 | [Micron’s Outlook Falls Short of Expectations](https://www.bloomberg.com/news/videos/2026-12-18/micron-s-outlook-falls-short-of-expectations-video) | Bloomberg · 18 Dec 07:48 |
| [Bloomberg · economics](https://feeds.bloomberg.com/economics/news.rss) | 8 | [Burnham Refuses to Rule Out Tax Rises in 2027’s Spending Review](https://www.bloomberg.com/news/articles/2026-12-18/burnham-refuses-to-rule-out-tax-rises-in-2027-s-spending-review) | Bloomberg · 18 Dec 07:00 |
| [Financial Times · home](https://www.ft.com/rss/home) | 8 | [Asian stocks post modest gains after big Wall Street jump](https://www.ft.com/content/ac21d00c-5b60-4c5b-8d37-207ae080376f?syn-25a6b1a6=1) | Financial Times · 18 Dec 07:02 |
| [Financial Times · technology](https://www.ft.com/technology?format=rss) | 8 | [AI: The CEO View](https://www.ft.com/content/2427d882-a192-47e1-87e0-8da450b3a1a4?syn-25a6b1a6=1) | Financial Times · 18 Dec 06:02 |
| [New York Times · business](https://rss.nytimes.com/services/xml/rss/nyt/Business.xml) | 8 | [Elizabeth Holmes Files Motion to Vacate Theranos Fraud Conviction](https://www.nytimes.com/2026/12/17/business/elizabeth-holmes-theranos-fraud-conviction-motion.html) | New York Times · 18 Dec 04:32 |
| [New York Times · technology](https://rss.nytimes.com/services/xml/rss/nyt/Technology.xml) | 8 | [Senators Skewer Howard Lutnick on Nvidia, Chips and China](https://www.nytimes.com/2026/12/17/business/economy/lutnick-nvidia-testimony-congress.html) | New York Times · 18 Dec 00:09 |
| [BBC · business](https://feeds.bbci.co.uk/news/business/rss.xml) | 8 | ['Judge me on the cost of living' says PM](https://www.bbc.co.uk/news/videos/cr15eed3kzyeo?at_medium=RSS&at_campaign=rss) | BBC · 18 Dec 07:00 |
| [The Guardian · business](https://www.theguardian.com/uk/business/rss) | 8 | [US commerce secretary faces furious bipartisan grilling over Nvidia…](https://www.theguardian.com/us-news/2026/dec/17/howard-lutnick-senate-questioning-family-ties-nvidia) | The Guardian · 17 Dec 20:15 |
| [The Economist · finance and economics](https://www.economist.com/finance-and-economics/rss.xml) | 5 | [AI will redraw the boundaries of companies](https://www.economist.com/finance-and-economics/2026/12/17/ai-will-redraw-the-boundaries-of-companies) | The Economist · 17 Dec 11:26 |
| [The Information](https://www.theinformation.com/feed) | 8 | [Amazon Ponders Escape From New York; Senate’s Nvidia Board Gambit](https://www.theinformation.com/articles/amazon-ponders-escape-new-york-senates-nvidia-board-gambit) | The Information · 18 Dec 02:01 |
| [Crunchbase News](https://news.crunchbase.com/feed/) | 4 | [Why This VC Plans His Exit Before He Even Invests](https://news.crunchbase.com/venture/navigate-ventures-ivan-nikkhoo-strategy-growth-rounds-interview/) | Crunchbase News · 17 Dec 13:00 |
| [TechCrunch · venture](https://techcrunch.com/category/venture/feed/) | 5 | [Fintech VC Ribbit Capital eyes $1.5B across 3 new funds](https://techcrunch.com/2026/12/16/fintech-vc-ribbit-capital-eyes-1-5b-across-three-new-funds/) | TechCrunch · 16 Dec 23:40 |
| [European Central Bank · press](https://www.ecb.europa.eu/rss/press.html) | 4 | [Christine Lagarde, Boris Vujčić: Monetary policy statement (with Q&A)](https://www.ecb.europa.eu//press/press_conference/monetary-policy-statement/2026/html/ecb.is261217~6ec8abb070.en.html) | European Central Bank · 17 Dec 15:00 |
| [Federal Reserve · press releases](https://www.federalreserve.gov/feeds/press_all.xml) | 4 | [Federal Reserve Board invites comment on proposal to update more…](https://www.federalreserve.gov/newsevents/pressreleases/bcreg20261217a.htm) | Federal Reserve · 17 Dec 21:30 |
| [Google News · funding rounds and acquisitions](https://news.google.com/search?q=startup+raises+funding+round+OR+tech+acquisition+acquires&hl=en-US&gl=US&ceid=US%3Aen) | 10 | [Airfield Bio Launches With $285M Series A for a Dual-Target COPD…](https://news.google.com/rss/articles/CBMiU0FVX3lxTE53TjRTdnRBUU5KemlEcnFaMG5GRzlZLTVWdjFwS3VXbnU3YWpGZDY5cXByWUljbmVjZ0FjV0ZKTmxMX0xXVkxBWjR4QWpGWC1HOTlZ?oc=5) | Wowtale · 18 Dec 07:21 |
| [Google News · IPOs and layoffs](https://news.google.com/search?q=tech+IPO+shares+debut+OR+tech+layoffs+job+cuts&hl=en-US&gl=US&ceid=US%3Aen) | 10 | [IBM Layoffs Alert: What to Know as IBM Slashes Hundreds of Jobs](https://news.google.com/rss/articles/CBMilgFBVV95cUxPZW15a0s3RjNOTFU0WkUzbXJ6WnY0Sk5obzlqN1QyODN3czB4S1VBeVhYTmM4cFFPWFZUQlR2RTNjcUVpSE9BUG80T18wQlVyc25reGY0R0pWRVZsRGJnbVFLWktKODQtUjVsX2lkQkdoWmx6VXFxT3UxUmx5UnItNDhibWQtY19yNk5OcWlXdFVYbUVLNkE?oc=5) | Yahoo Finance · 17 Dec 22:32 |

</details>

<a id="src-markets"></a>

<details>
<summary><b>Crypto & launches</b> · 40 items from 3/3 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [CoinGecko · trending coins (searches, 24 h)](https://www.coingecko.com/en/highlights/trending-crypto) | 15 | [Bitcoin (BTC)](https://www.coingecko.com/en/coins/bitcoin) | $44,747.85 · -0.8% 24h |
| [CoinGecko · top 15 by market cap](https://www.coingecko.com/) | 15 | [Bitcoin (BTC)](https://www.coingecko.com/en/coins/bitcoin) | $44,816.00 · -0.7% 24h |
| [Launch Library 2 · next orbital launches](https://thespacedevs.com/llapi) | 10 | [Long March 6A \| Unknown Payload](https://ll.thespacedevs.com/2.2.0/launch/71b49ac5-941f-4804-9943-e9346877914a/) | NET 18 Dec 18:10 · Go |

</details>

<a id="src-community"></a>

<details>
<summary><b>Community</b> · 49 items from 4/4 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [Lobsters · hottest](https://lobste.rs/) | 15 | [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | 119 score · 10 comments |
| [Dev.to · top today](https://dev.to/top/day) | 10 | [Vanishing Into a Meme Blog, Coming Out With a Career: My DEV Origin…](https://dev.to/devengers/vanishing-into-a-meme-blog-coming-out-with-a-career-my-dev-origin-story-lmf) | 56 reactions · 16 comments |
| [Stack Overflow · hot questions](https://stackoverflow.com/questions?tab=Hot) | 9 | [Repeated pump queries keep paying a schema-fetch cost on a…](https://stackoverflow.com/questions/80023687/repeated-pump-queries-keep-paying-a-schema-fetch-cost-on-a-template-backed-devic) | 0 score · 1 answers · 24 views |
| [Product Hunt · newest featured](https://www.producthunt.com/) | 15 | [LayerPx](https://www.producthunt.com/products/layer-4) | Featured launch |

</details>

<a id="src-news"></a>

<details>
<summary><b>Tech news</b> · 47 items from 9/9 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [Techmeme](https://www.techmeme.com/feed.xml) | 6 | [Google Search now requires users to sign in to view results beyond…](https://www.techmeme.com/261218/p4#a261218p4) | Techmeme · 18 Dec 07:35 |
| [The Verge](https://www.theverge.com/rss/index.xml) | 6 | [Meta’s massive AI data center is putting Congress’ new permitting…](https://www.theverge.com/ai-artificial-intelligence/1058774/meta-ai-data-center-baaja-permitting-law) | The Verge · 18 Dec 03:01 |
| [TechCrunch](https://techcrunch.com/feed/) | 6 | [Thinking Machines launches its real-time AI model in limited…](https://techcrunch.com/2026/12/17/thinking-machines-launches-its-real-time-ai-model-in-limited-preview-about-seven-months-after-first-showing-it/) | TechCrunch · 18 Dec 02:32 |
| [Ars Technica](https://feeds.arstechnica.com/arstechnica/technology-lab) | 0 | — | nothing in the window today |
| [LWN.net](https://lwn.net/headlines/rss) | 5 | [Systemd v263 released](https://lwn.net/Articles/1114741/) | LWN.net · 17 Dec 16:53 |
| [The Hacker News](https://feeds.feedburner.com/TheHackersNews) | 6 | [Critical ServiceNow AI Platform Bug Exploited in Attacks Allows…](https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html) | The Hacker News · 18 Dec 06:21 |
| [BleepingComputer](https://www.bleepingcomputer.com/feed/) | 6 | [Booking.com warns of third-party breach exposing ID verification data](https://www.bleepingcomputer.com/news/security/bookingcom-warns-of-third-party-breach-exposing-id-verification-data/) | BleepingComputer · 17 Dec 21:19 |
| [GitHub Changelog](https://github.blog/changelog/feed/) | 6 | [Corrected VS Code agent counts in Copilot usage metrics](https://blog.github.com/changelog/2026-12-17-corrected-vs-code-agent-counts-in-copilot-usage-metrics/) | GitHub Changelog · 18 Dec 01:58 |
| [Simon Willison](https://simonwillison.net/atom/everything/) | 6 | [Quoting Gilad Edelman](https://simonwillison.net/2026/Dec/18/gilad-edelman/) | Simon Willison · 18 Dec 01:27 |

</details>

<a id="src-industry-news"></a>

<details>
<summary><b>Industry outlets</b> · 178 items from 33/34 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [Finextra](https://www.finextra.com/rss/headlines.aspx) | 6 | [Closing the Dispute Gap: How Closer Collaboration Can Reduce…](https://www.finextra.com/event-info/646/closing-the-dispute-gap-how-closer-collaboration-can-reduce-chargebacks?utm_medium=rssfinextra&utm_source=finextrafeed) | Finextra · 17 Feb 16:00 |
| [PYMNTS](https://www.pymnts.com/feed/) | 6 | [Justice Department Fines Block $964 Million for Cash App Compliance…](https://www.pymnts.com/legal/aml/2026/justice-department-fines-block-964-million-for-cash-app-compliance-failures/) | PYMNTS · 18 Dec 04:01 |
| [CoinDesk](https://www.coindesk.com/arc/outboundfeeds/rss/) | 6 | [Bitcoin developers pitch 'Waystone' to guard against quantum computers](https://www.coindesk.com/tech/2026/12/18/bitcoin-developers-pitch-waystone-to-guard-against-quantum-computers) | CoinDesk · 18 Dec 06:30 |
| [Decrypt](https://decrypt.co/feed) | 6 | [Ledger Customer Data Exposed Again, This Time Through Bitcoin Wallet…](https://decrypt.co/385337/ledger-customer-data-exposed-bitcoin-wallet-yotpo-breach) | Decrypt · 17 Dec 23:59 |
| [STAT News](https://www.statnews.com/feed/) | 6 | [STAT+: FDA approves next-generation weight loss treatment from Novo…](https://www.statnews.com/2026/12/17/fda-approves-cagrisema-weight-loss-treatment-glemway/?utm_campaign=rss) | STAT News · 17 Dec 23:22 |
| [The Robot Report](https://www.therobotreport.com/feed/) | skipped | — | HTTP 403 |
| [IEEE Spectrum Robotics](https://spectrum.ieee.org/feeds/topic/robotics.rss) | 3 | [Ping-Pong Robot Is a Breakthrough for Humanoids](https://spectrum.ieee.org/ping-pong-humanoid-robot) | IEEE Spectrum Robotics · 16 Dec 16:00 |
| [IEEE Spectrum Semiconductors](https://spectrum.ieee.org/feeds/topic/semiconductors.rss) | 1 | [Could Hardwired Hardware Pause Frontier AI Development?](https://spectrum.ieee.org/hardwired-pause-ai-frontier-models) | IEEE Spectrum Semiconductors · 17 Dec 15:00 |
| [EE Times](https://www.eetimes.com/feed/) | 6 | [STMicro Hopes Its Manufacturing Expertise Will Unlock Optical…](https://www.eetimes.com/stmicro-hopes-its-manufacturing-expertise-will-unlock-optical-connectivity-for-ai/) | EE Times · 17 Dec 20:10 |
| [SemiWiki](https://semiwiki.com/feed/) | 5 | [Scaling Optical Interconnects: The Production Test Challenge](https://semiwiki.com/semiconductor-manufacturers/teradyne/375899-optical-testing-becomes-critical-to-scaling-ai-infrastructure/) | SemiWiki · 17 Dec 19:00 |
| [Canary Media](https://www.canarymedia.com/rss.rss) | 6 | [Nation’s first carbon-capture gas plant sparks backlash in Illinois](https://www.canarymedia.com/articles/carbon-capture/nations-first-carbon-capture-plant-backlash) | Canary Media · 17 Dec 23:00 |
| [Electrek](https://electrek.co/feed/) | 6 | [Colorado is offering up to $7,500 off a new EV – but there’s a catch](https://electrek.co/2026/12/17/colorado-is-offering-up-to-7500-off-a-new-ev-but-theres-a-catch/) | Electrek · 18 Dec 00:36 |
| [CleanTechnica](https://cleantechnica.com/feed/) | 6 | [New Software: ’Tis the Season](https://cleantechnica.com/2026/12/17/new-software-tis-the-season/) | CleanTechnica · 18 Dec 05:08 |
| [EIA Today in Energy](https://www.eia.gov/rss/todayinenergy.xml) | 1 | [Global seaborne diesel exports recovered in October](https://www.eia.gov/todayinenergy/detail.php?id=68624) | EIA Today in Energy · 17 Dec 15:00 |
| [Modern Retail](https://www.modernretail.co/feed/) | 6 | [How Walmart is testing the premium beauty proposition](https://www.modernretail.co/marketing/how-walmart-is-testing-the-premium-beauty-proposition/?utm_campaign=modernretaildis&utm_medium=rss&utm_source=general-rss) | Modern Retail · 18 Dec 06:00 |
| [Retail Dive](https://www.retaildive.com/feeds/news/) | 6 | [New York City passes bill tightening oversight on Amazon delivery…](https://www.retaildive.com/news/new-york-city-passes-bill-tightening-oversight-on-amazon-delivery-model/886254/) | Retail Dive · 17 Dec 23:01 |
| [Digital Commerce 360](https://www.digitalcommerce360.com/feed/) | 6 | [Ikea begins daily driverless trucking service with Kodiak AI in Texas](https://www.digitalcommerce360.com/2026/12/17/ikea-driverless-trucks-from-kodiak/) | Digital Commerce 360 · 17 Dec 21:50 |
| [GamesIndustry.biz](https://www.gamesindustry.biz/feed) | 6 | [GTA 6 stole the most players from Minecraft](https://www.gamesindustry.biz/gta-6-stole-the-most-players-from-minecraft) | GamesIndustry.biz · 17 Dec 18:51 |
| [Game Developer](https://www.gamedeveloper.com/rss.xml) | 6 | [Report: Head of Halo Studios Pierre Hintze is departing the company](https://www.gamedeveloper.com/console/report-head-of-halo-studios-pierre-hintze-is-departing-the-company) | Game Developer · 17 Dec 20:45 |
| [UploadVR](https://www.uploadvr.com/rss/) | 6 | [Formation Impressions: A Fun But Difficult Flight](https://www.uploadvr.com/formation-impressions-a-fun-but-difficult-flight/) | UploadVR · 17 Dec 21:15 |
| [TechCrunch Enterprise](https://techcrunch.com/category/enterprise/feed/) | 4 | [Nvidia reportedly pauses AI chip shipments to China](https://techcrunch.com/2026/12/15/nvidia-reportedly-pauses-ai-chip-shipments-to-china/) | TechCrunch Enterprise · 15 Dec 16:11 |
| [EdSurge](https://www.edsurge.com/articles_rss) | 6 | [After Reading and Writing: Why the Essay Was Always a Proxy for…](https://www.edsurge.com/news/after-reading-and-writing-why-the-essay-was-always-a-proxy-for-something-else) | EdSurge · 17 Dec 01:00 |
| [Class Central](https://www.classcentral.com/report/feed/) | 2 | [Inside the Coding Tests Google, Meta and Netflix Use: What Happens…](https://www.classcentral.com/report/codesignal-coding-tests/) | Class Central · 17 Dec 09:45 |
| [Nieman Lab](https://www.niemanlab.org/feed/) | 6 | [Fact-checkers get the AI programmer treatment](https://www.niemanlab.org/2026/12/fact-checkers-get-the-ai-programmer-treatment/) | Nieman Lab · 17 Dec 14:46 |
| [Tubefilter](https://www.tubefilter.com/feed/) | 6 | [Fox Creator Studios is turning brands into “co-stars” for a new…](https://www.tubefilter.com/2026/12/17/fox-creator-studios-speeed-emelia-hartford-josh-richards-branded-shows-att-dodge-toyota-modelo-creator-ads/) | Tubefilter · 18 Dec 04:30 |
| [SpaceNews](https://spacenews.com/feed/) | 6 | [Using space to fix the weather forecast with Rei Goffer](https://spacenews.com/using-space-to-fix-the-weather-forecast-with-rei-goffer/) | SpaceNews · 17 Dec 19:31 |
| [NASA news releases](https://www.nasa.gov/news-release/feed/) | 6 | [APOD: 2026 December 18 – Candidate GRB Lens Pair](https://science.nasa.gov/image-article/apod-2026-december-18-candidate-grb-lens-pair/) | NASA news releases · 18 Dec 06:05 |
| [TechCrunch Transportation](https://techcrunch.com/category/transportation/feed/) | 6 | [Tesla Cybercab crash in Texas comes amid robotaxi expansion](https://techcrunch.com/2026/12/17/tesla-cybercab-crash-in-texas-comes-amid-robotaxi-expansion/) | TechCrunch Transportation · 17 Dec 23:55 |
| [EFF Deeplinks](https://www.eff.org/rss/updates.xml) | 6 | [Google, Don’t Stop with Schools. Give Everyone a Choice Over AI in…](https://www.eff.org/deeplinks/2026/12/google-dont-stop-schools-give-everyone-choice-over-ai-search) | EFF Deeplinks · 17 Dec 22:52 |
| [European Commission press corner](https://ec.europa.eu/commission/presscorner/api/rss?language=en) | 6 | [Statement by Executive Vice-President Virkkunen and Commissioners…](https://ec.europa.eu/commission/presscorner/detail/en/statement_26_2879) | European Commission press corner · 17 Dec 17:50 |
| [9to5Mac](https://9to5mac.com/feed/) | 6 | [OpenAI rolls out its first ChatGPT app for Apple Watch with Dots…](https://9to5mac.com/2026/12/17/chatgpt-apple-watch-dots-mac-menu-bar/) | 9to5Mac · 18 Dec 03:58 |
| [Android Police](https://www.androidpolice.com/feed/) | 6 | [Google is ending unrestricted anonymous search after decades](https://www.androidpolice.com/google-is-ending-unrestricted-anonymous-search-after-decades/) | Android Police · 18 Dec 05:08 |
| [Tech.eu](https://tech.eu/feed/) | 6 | [KIME raises €5.8M to help companies market to AI agents](https://tech.eu/2026/12/17/kime-raises-eur58m-to-help-companies-market-to-ai-agents/) | Tech.eu · 17 Dec 15:16 |
| [Sifted](https://sifted.eu/feed) | 6 | [Europe’s most active deeptech investors of 2026](https://sifted.eu/articles/europes-most-active-deeptech-investors-of-2026/) | Sifted · 18 Dec 06:00 |

</details>

<a id="src-pulse"></a>

<details>
<summary><b>Public pulse</b> · 77 items from 5/5 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [Google Trends · daily searches (US and DE)](https://trends.google.com/trending) | 20 | [tom hiddleston](https://trends.google.com/trending?geo=US&q=tom%20hiddleston) | 500+ searches (US) |
| [Wikipedia · most read yesterday (English)](https://en.wikipedia.org/wiki/Special:TopViews) | 15 | [.xxx](https://en.wikipedia.org/wiki/.xxx) | 261.2k views |
| [Mastodon · most shared links (mastodon.social)](https://mastodon.social/explore/links) | 12 | [Microsoft: Users may need to reinstall Windows to fix update failures](https://www.bleepingcomputer.com/news/microsoft/microsoft-warns-update-failures-may-require-a-windows-reinstall/) | BleepingComputer · 17 Dec 13:21 |
| [Mastodon · trending hashtags (mastodon.social)](https://mastodon.social/explore/tags) | 15 | [#SlowAndSteadyASong](https://mastodon.social/tags/slowandsteadyasong) | 304 posts / 2 days |
| [Bluesky · trending topics](https://bsky.app/) | 15 | [Epstein files release](https://bsky.app/profile/did:plc:qrz3lhbyuxbeilrc6nekdqme/feed/01222edc9c98) | — |

</details>

<a id="src-windows"></a>

<details>
<summary><b>Week, month and year lists</b> · 252 items from 13/13 sources</summary>

| Source | Items | #1 item | Key metric |
| --- | --- | --- | --- |
| [GitHub trending · this week](https://github.com/trending?since=weekly) | 15 | [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | 19.4k stars · +8,324 this week |
| [GitHub · new repos gaining stars (created in the last 7 days)](https://docs.github.com/en/rest/search/search#search-repositories) | 40 | [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 27.3k stars · created 15 Dec |
| [Hacker News · best of the week](https://news.ycombinator.com/best) | 10 | [The end of Anna's Archive](https://annas-archive.gl/) | 3,883 pts · 1,083 comments |
| [Dev.to · top this week](https://dev.to/top/week) | 10 | [TypeScript Is Not Your Friend: The Illusion of Safety](https://dev.to/sylwia-lask/typescript-is-not-your-friend-the-illusion-of-safety-5d58) | 211 reactions · 121 comments |
| [Hugging Face · papers of the week](https://huggingface.co/papers) | 20 | [360°-JEPA: Latent Prediction Is All You Need](https://huggingface.co/papers/2612.22573) | 273 upvotes |
| [GitHub trending · this month](https://github.com/trending?since=monthly) | 17 | [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) | 45.4k stars · +39,703 this month |
| [GitHub · most-starred repos created in the last 30 days](https://docs.github.com/en/rest/search/search#search-repositories) | 25 | [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 31.6k stars · created 2 Dec |
| [Hacker News · best of the last 30 days](https://news.ycombinator.com/best) | 20 | [The end of Anna's Archive](https://annas-archive.gl/) | 3,883 pts · 1,083 comments |
| [Dev.to · top this month](https://dev.to/top/month) | 15 | [DEV Wrapped 2026: A Little Year-End Surprise for Our Community ](https://dev.to/hemapriya_kanagala/dev-wrapped-2026-a-little-year-end-surprise-for-our-community-16la) | 254 reactions · 120 comments |
| [Hugging Face · papers of the month](https://huggingface.co/papers) | 20 | [360°-JEPA: Latent Prediction Is All You Need](https://huggingface.co/papers/2612.22573) | 273 upvotes |
| [GitHub · most-starred repos created in the last 365 days](https://docs.github.com/en/rest/search/search#search-repositories) | 25 | [Jia-Ethan/codex-keysmith](https://github.com/Jia-Ethan/codex-keysmith) | 4.8k stars · created 28 Jun |
| [Hacker News · best of the last 365 days](https://news.ycombinator.com/best) | 20 | [Don't post generated/AI-edited comments. HN is for conversation…](https://news.ycombinator.com/newsguidelines.html#generated) | 4,229 pts · 1,668 comments |
| [Dev.to · top this year](https://dev.to/top/year) | 15 | [A New Chapter: DEV is Joining Forces with Major League Hacking (MLH)](https://dev.to/devteam/a-new-chapter-dev-is-joining-forces-with-major-league-hacking-mlh-3kfd) | 455 reactions · 128 comments |

</details>

<a id="status"></a>

## Platform status

Incidents in the last 72 hours on platforms and AI APIs most teams depend on.

### GitHub status · incidents (last 72 h)

<sub>[githubstatus.com](https://www.githubstatus.com) · fetched 07:51 Europe/Berlin · Statuspage public API</sub>

| # | Incident | Service | Components | Impact | Status | Started | Seen on | Industry | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Incident with GitHub Services](https://stspg.io/bnq8nqh1cvg9) | GitHub | — | none | resolved | 17 Dec 18:10 | 1 | Cloud | [GitHub status](https://www.githubstatus.com) |
| 2 | [Disruption with some GitHub services due to Docker outage](https://stspg.io/hg6l0hwynzn8) | GitHub | — | minor | resolved | 16 Dec 22:05 | 1 | Cloud | [GitHub status](https://www.githubstatus.com) |

### Cloudflare status · incidents (last 72 h)

<sub>[cloudflarestatus.com](https://www.cloudflarestatus.com) · fetched 07:51 Europe/Berlin · Statuspage public API</sub>

| # | Incident | Service | Components | Impact | Status | Started | Seen on | Industry | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Increased latency and packet loss in Mumbai and New Delhi.](https://www.cloudflarestatus.com/incidents/2m7q8p369qhi) | Cloudflare | Mumbai, India - (BOM), New Delhi, India - (DEL) | minor | monitoring | 18 Dec 07:34 | 1 | Cloud | [Cloudflare status](https://www.cloudflarestatus.com) |
| 2 | [Network Performance Issues in Asia Pacific](https://www.cloudflarestatus.com/incidents/yjleq6nkou95) | Cloudflare | Network | minor | resolved | 17 Dec 13:29 | 1 | Cloud | [Cloudflare status](https://www.cloudflarestatus.com) |
| 3 | [Increased HTTP Response Times](https://www.cloudflarestatus.com/incidents/kd9clyqk8rp5) | Cloudflare | CDN/Cache | minor | identified | 17 Dec 18:15 | 1 | Cloud | [Cloudflare status](https://www.cloudflarestatus.com) |

<details>
<summary>Show 5 more</summary>

| # | Incident | Service | Components | Impact | Status | Started | Seen on | Industry | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [Elevated write errors for R2 Object Storage](https://www.cloudflarestatus.com/incidents/p99730j8ttvg) | Cloudflare | R2 | minor | resolved | 16 Dec 19:10 | 1 | Cloud | [Cloudflare status](https://www.cloudflarestatus.com) |
| 5 | [Magic Transit packet loss in São Paulo](https://www.cloudflarestatus.com/incidents/228mnyxy3xlo) | Cloudflare | — | minor | resolved | 16 Dec 17:20 | 1 | Cloud | [Cloudflare status](https://www.cloudflarestatus.com) |
| 6 | [R2 performance issues in Chicago, Illinois](https://www.cloudflarestatus.com/incidents/6owxhywx68cl) | Cloudflare | Chicago, United States - (ORD), R2 | minor | resolved | 16 Dec 09:09 | 1 | Cloud | [Cloudflare status](https://www.cloudflarestatus.com) |
| 7 | [AI Gateway Meta models returning 503 errors](https://www.cloudflarestatus.com/incidents/v7x1svm4k0n6) | Cloudflare | AI Gateway | minor | resolved | 15 Dec 17:23 | 1 | Cloud | [Cloudflare status](https://www.cloudflarestatus.com) |
| 8 | [Cloudflare Workers API Error](https://www.cloudflarestatus.com/incidents/opouehn312z5) | Cloudflare | Workers | minor | resolved | 15 Dec 19:34 | 1 | Cloud | [Cloudflare status](https://www.cloudflarestatus.com) |

</details>

### Anthropic status · incidents (last 72 h)

_Nothing in this window today._ <sub>[status.anthropic.com](https://status.anthropic.com) · fetched 07:51 Europe/Berlin</sub>

### OpenAI status · incidents (last 72 h)

<sub>[status.openai.com](https://status.openai.com) · fetched 07:51 Europe/Berlin · Statuspage public API</sub>

| # | Incident | Service | Components | Impact | Status | Started | Seen on | Industry | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Issue creating new support requests](https://status.openai.com) | OpenAI | — | none | monitoring | 18 Dec 01:02 | 1 | AI | [OpenAI status](https://status.openai.com) |
| 2 | [Elevated errors with ChatGPT Work conversations](https://status.openai.com) | OpenAI | — | none | resolved | 18 Dec 04:17 | 1 | AI | [OpenAI status](https://status.openai.com) |
| 3 | [Elevated errors with ChatGPT conversations](https://status.openai.com) | OpenAI | — | minor | resolved | 17 Dec 18:08 | 1 | AI | [OpenAI status](https://status.openai.com) |

<details>
<summary>Show 2 more</summary>

| # | Incident | Service | Components | Impact | Status | Started | Seen on | Industry | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | [Some private plugin skills may not load in ChatGPT](https://status.openai.com) | OpenAI | — | minor | resolved | 15 Dec 21:25 | 1 | AI | [OpenAI status](https://status.openai.com) |
| 5 | [Elevated errors with Responses API background mode](https://status.openai.com) | OpenAI | — | minor | resolved | 15 Dec 10:46 | 1 | AI | [OpenAI status](https://status.openai.com) |

</details>

### Mistral AI status · incidents (last 72 h)

_Nothing in this window today._ <sub>[status.mistral.ai](https://status.mistral.ai) · fetched 07:51 Europe/Berlin</sub>

### Cohere status · incidents (last 72 h)

_Nothing in this window today._ <sub>[status.cohere.com](https://status.cohere.com) · fetched 07:51 Europe/Berlin</sub>

### Perplexity status · incidents (last 72 h)

_Nothing in this window today._ <sub>[status.perplexity.com](https://status.perplexity.com) · fetched 07:51 Europe/Berlin</sub>

### ElevenLabs status · incidents (last 72 h)

_Nothing in this window today._ <sub>[status.elevenlabs.io](https://status.elevenlabs.io) · fetched 07:51 Europe/Berlin</sub>

<a id="x"></a>

## Tech on X

_No tech topics in today's X trend lists, or the lists were not captured yet._

<a id="maintainer"></a>

## From the maintainer

The maintainer's own projects. **This is not a ranking.** They show up in the tables above only when a source listed them on its own.

- [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) — Avoid common App Store and Google Play rejections. Open playbook and pre-submission guard with 128 documented rejection patterns and fixes, privacy manifest and Data safety checks, 117 tracked deadlines (EU AI Act, DSA, COPPA, age laws), and a skill for AI coding agents. (12,027 stars)
- [mjmirza/hetzner-mcp](https://github.com/mjmirza/hetzner-mcp) — Enterprise-grade Model Context Protocol server for the full Hetzner platform. Cloud, Storage Box, and Robot dedicated servers. Cost-guarded, security-hardened, every endpoint live-tested. (25 stars)
- [mjmirza/patterns](https://github.com/mjmirza/patterns) — Master level software patterns reference. 18 dimensions per entry, every claim cited and verified. (20 stars)

<a id="archive"></a>

## Archive

<details>
<summary>Every past day</summary>

- [18 December 2026](archive/2026/12/2026-12-18.md)
- [2 December 2026](archive/2026/12/2026-12-02.md)
- [30 November 2026](archive/2026/11/2026-11-30.md)
- [28 November 2026](archive/2026/11/2026-11-28.md)
- [27 November 2026](archive/2026/11/2026-11-27.md)
- [26 November 2026](archive/2026/11/2026-11-26.md)
- [25 November 2026](archive/2026/11/2026-11-25.md)
- [24 November 2026](archive/2026/11/2026-11-24.md)
- [23 November 2026](archive/2026/11/2026-11-23.md)
- [22 November 2026](archive/2026/11/2026-11-22.md)
- [21 November 2026](archive/2026/11/2026-11-21.md)
- [20 November 2026](archive/2026/11/2026-11-20.md)
- [19 November 2026](archive/2026/11/2026-11-19.md)

</details>

## Contribute

- Submit a repo with the [issue form](https://github.com/mjmirza/awesome-trending/issues/new?template=submit-repo.yml). Tables are rebuilt from the sources every morning.
- Found it useful? A star helps other people find it. Spotted a wrong number? Open an issue with the row.
- How items are scored, clustered and sorted into industries: [docs/methodology.md](docs/methodology.md).
- Full source list and how to run it: [CONTRIBUTING.md](CONTRIBUTING.md) · [badge](docs/badge.md).
- License: [OpenRoots Agent License 2.3](LICENSE) (SPDX `LicenseRef-OpenRoots-ORA-2.3`). Free and unconditional at or below USD 20,000,000 annual revenue, and for any individual, nonprofit, school, or government body at any size. Above that threshold, a small self-reported royalty applies, capped per year. AI training on this work is not granted by either tier and needs a separate Compute license; human reading and search indexing are unaffected. Canonical text: [openroots.org/licenses/ora/2.3](https://openroots.org/licenses/ora/2.3).

<a id="sources"></a>

## Sources

Fetched 18 December 2026 at 07:51 Europe/Berlin (UTC+1). Every figure comes from the source in its row. A dash means the source gave no number. Nothing is estimated or invented.

| # | Source | Status | Items | Rank use | Fetched | How it is read |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [GitHub trending · today](https://github.com/trending?since=daily) | OK | 11 | ranked | 07:51 | 11 repos in the order GitHub shows them |
| 2 | [GitHub trending · this week](https://github.com/trending?since=weekly) | OK | 15 | ranked | 07:51 | 15 repos in the order GitHub shows them |
| 3 | [GitHub trending · Python](https://github.com/trending/python?since=daily) | OK | 9 | ranked | 07:51 | 9 repos in the order GitHub shows them |
| 4 | [GitHub trending · TypeScript](https://github.com/trending/typescript?since=daily) | OK | 10 | ranked | 07:51 | 10 repos in the order GitHub shows them |
| 5 | [GitHub trending · Rust](https://github.com/trending/rust?since=daily) | OK | 10 | ranked | 07:51 | 10 repos in the order GitHub shows them |
| 6 | [GitHub trending · Go](https://github.com/trending/go?since=daily) | OK | 10 | ranked | 07:51 | 10 repos in the order GitHub shows them |
| 7 | [GitHub · new repos gaining stars (created in the last 7 days)](https://docs.github.com/en/rest/search/search#search-repositories) | OK | 40 | ranked | 07:51 | GitHub search API, sorted by stars; 40 repos that state a licence and a description |
| 8 | [Maintainer repos (not a ranking)](https://github.com/mjmirza) | OK | 3 | unranked | 07:51 | GitHub search API, repo: qualifiers |
| 9 | [Hacker News · front page](https://news.ycombinator.com/) | OK | 20 | ranked | 07:51 | Algolia HN API, front_page tag, sorted by points |
| 10 | [Hacker News · Show HN (last 24 h)](https://news.ycombinator.com/show) | OK | 10 | ranked | 07:51 | Algolia HN API, show_hn posts from the last 24 h, sorted by points |
| 11 | [Hacker News · Ask HN (last 24 h)](https://news.ycombinator.com/ask) | OK | 8 | ranked | 07:51 | Algolia HN API, ask_hn posts from the last 24 h, sorted by comments |
| 12 | [Hacker News · best of the week](https://news.ycombinator.com/best) | OK | 10 | ranked | 07:51 | Algolia HN API, stories from the last 7 days with 300+ points |
| 13 | [Hugging Face · trending models](https://huggingface.co/models?sort=trending) | OK | 15 | ranked | 07:51 | Hub API sort=trendingScore; downloads are the Hub's last-30-days count |
| 14 | [Hugging Face · trending Spaces](https://huggingface.co/spaces?sort=trending) | OK | 12 | ranked | 07:51 | Hub API sort=trendingScore |
| 15 | [Hugging Face · trending datasets](https://huggingface.co/datasets?sort=trending) | OK | 12 | ranked | 07:51 | Hub API sort=trendingScore; downloads are the Hub's last-30-days count |
| 16 | [Hugging Face · daily papers](https://huggingface.co/papers) | OK | 15 | ranked | 07:51 | daily_papers API, sorted by community upvotes |
| 17 | [arXiv · newest by category](https://arxiv.org/) | OK | 45 | unranked | 07:51 | export API, newest submissions in cs.AI, cs.CL, cs.LG, cs.CV, cs.CR, cs.SE, cs.RO, q-bio.*, q-fin.* |
| 18 | [MCP Registry · new and updated servers (24 h)](https://registry.modelcontextprotocol.io/) | OK | 12 | unranked | 07:51 | official registry API, 341 distinct servers published or updated in the last 24 h |
| 19 | [Smithery · most-used MCP servers](https://smithery.ai/) | Skipped | 0 | ranked | 07:51 | network error ([SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1029)) |
| 20 | [OpenRouter · newest models](https://openrouter.ai/models) | OK | 10 | unranked | 07:51 | public models API (472 models listed), newest first; prices in USD per 1M tokens |
| 21 | [OpenAI News](https://openai.com/news/rss.xml) | OK | 4 | unranked | 07:51 | feed, items from the last 168 h (16 found) |
| 22 | [Google AI blog](https://blog.google/technology/ai/rss/) | OK | 4 | unranked | 07:51 | feed, items from the last 168 h (8 found) |
| 23 | [Google DeepMind blog](https://deepmind.google/blog/rss.xml) | OK | 4 | unranked | 07:51 | feed, items from the last 168 h (6 found) |
| 24 | [Hugging Face blog](https://huggingface.co/blog/feed.xml) | OK | 4 | unranked | 07:51 | feed, items from the last 168 h (11 found) |
| 25 | [npm · top packages for MCP, AI agents and LLMs](https://www.npmjs.com/) | OK | 20 | ranked | 07:51 | registry search API, keywords mcp, ai-agent and llm; weekly downloads as npm reports them |
| 26 | [PyPI · latest releases of key AI and Python packages](https://pypi.org/) | OK | 14 | unranked | 07:51 | PyPI JSON API for versions; weekly downloads from pypistats.org |
| 27 | [crates.io · most downloaded recently](https://crates.io/) | OK | 24 | unranked | 07:51 | summary API; 'recent downloads' is crates.io's 90-day count |
| 28 | [jsDelivr · top npm packages by CDN hits this week](https://www.jsdelivr.com/statistics) | OK | 15 | ranked | 07:51 | public data API, period=week; change is against the previous week |
| 29 | [Docker Hub · official images updated in the last 48 h](https://hub.docker.com/search?badges=official) | OK | 12 | unranked | 07:51 | Hub API, library namespace ordered by last update, sorted by total pulls |
| 30 | [GitHub releases · major projects (last 72 h)](https://github.com/) | OK | 25 | unranked | 07:52 | public releases.atom feeds of 28 projects |
| 31 | [CISA KEV · known exploited vulnerabilities (last 14 days)](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) | OK | 20 | unranked | 07:51 | catalog version 2026.12.17, 1,853 entries in total; 42 added in the last 14 days, newest 20 listed |
| 32 | [NVD · critical CVEs published in the last 48 h](https://nvd.nist.gov/vuln/search) | OK | 15 | unranked | 07:51 | CVE API 2.0, 21 CVEs with a CVSS v3 severity of CRITICAL published in the window |
| 33 | [ENISA EUVD · latest vulnerabilities](https://euvd.enisa.europa.eu/) | OK | 8 | unranked | 07:51 | EU Vulnerability Database public API, sorted by base score |
| 34 | [GitHub status · incidents (last 72 h)](https://www.githubstatus.com) | OK | 2 | unranked | 07:51 | Statuspage public API |
| 35 | [Cloudflare status · incidents (last 72 h)](https://www.cloudflarestatus.com) | OK | 8 | unranked | 07:51 | Statuspage public API |
| 36 | [Dev.to · top today](https://dev.to/top/day) | OK | 10 | ranked | 07:51 | Forem API top=1 |
| 37 | [Dev.to · top this week](https://dev.to/top/week) | OK | 10 | ranked | 07:51 | Forem API top=7 |
| 38 | [Lobsters · hottest](https://lobste.rs/) | OK | 15 | ranked | 07:51 | official hottest.json |
| 39 | [Stack Overflow · hot questions](https://stackoverflow.com/questions?tab=Hot) | OK | 9 | ranked | 07:51 | Stack Exchange API 2.3, sort=hot, downvoted questions left out (quota left today: 299) |
| 40 | [Product Hunt · newest featured](https://www.producthunt.com/) | OK | 15 | unranked | 07:51 | public Atom feed (the feed carries no vote counts) |
| 41 | [Techmeme](https://www.techmeme.com/feed.xml) | OK | 6 | unranked | 07:51 | feed, items from the last 36 h (15 found) |
| 42 | [The Verge](https://www.theverge.com/rss/index.xml) | OK | 6 | unranked | 07:51 | feed, items from the last 36 h (10 found) |
| 43 | [TechCrunch](https://techcrunch.com/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 36 h (20 found) |
| 44 | [Ars Technica](https://feeds.arstechnica.com/arstechnica/technology-lab) | OK | 0 | unranked | 07:51 | feed, items from the last 36 h (0 found) |
| 45 | [LWN.net](https://lwn.net/headlines/rss) | OK | 5 | unranked | 07:51 | feed, items from the last 36 h (5 found) |
| 46 | [The Hacker News](https://feeds.feedburner.com/TheHackersNews) | OK | 6 | unranked | 07:51 | feed, items from the last 36 h (19 found) |
| 47 | [BleepingComputer](https://www.bleepingcomputer.com/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 36 h (15 found) |
| 48 | [GitHub Changelog](https://github.blog/changelog/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 36 h (10 found) |
| 49 | [Simon Willison](https://simonwillison.net/atom/everything/) | OK | 6 | unranked | 07:51 | feed, items from the last 36 h (8 found) |
| 50 | [Google Trends · daily searches (US and DE)](https://trends.google.com/trending) | OK | 20 | ranked | 07:51 | Trending now RSS; search volume is Google's approximate bucket |
| 51 | [Wikipedia · most read yesterday (English)](https://en.wikipedia.org/wiki/Special:TopViews) | OK | 15 | ranked | 07:51 | Wikimedia pageviews API, 17 December 2026 (UTC day), main page and special pages left out |
| 52 | [Mastodon · trending hashtags (mastodon.social)](https://mastodon.social/explore/tags) | OK | 15 | ranked | 07:51 | instance trends API; uses and accounts summed over the last two days |
| 53 | [Mastodon · most shared links (mastodon.social)](https://mastodon.social/explore/links) | OK | 12 | ranked | 07:51 | instance trends API; shares summed over the last two days |
| 54 | [Bluesky · trending topics](https://bsky.app/) | OK | 15 | ranked | 07:51 | public AppView API getTrendingTopics |
| 55 | [Finextra](https://www.finextra.com/rss/headlines.aspx) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (39 found) |
| 56 | [PYMNTS](https://www.pymnts.com/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (10 found) |
| 57 | [CoinDesk](https://www.coindesk.com/arc/outboundfeeds/rss/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (15 found) |
| 58 | [Decrypt](https://decrypt.co/feed) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (35 found) |
| 59 | [STAT News](https://www.statnews.com/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (20 found) |
| 60 | [The Robot Report](https://www.therobotreport.com/feed/) | Skipped | 0 | unranked | 07:51 | HTTP 403 |
| 61 | [IEEE Spectrum Robotics](https://spectrum.ieee.org/feeds/topic/robotics.rss) | OK | 3 | unranked | 07:51 | feed, items from the last 168 h (3 found) |
| 62 | [IEEE Spectrum Semiconductors](https://spectrum.ieee.org/feeds/topic/semiconductors.rss) | OK | 1 | unranked | 07:51 | feed, items from the last 168 h (1 found) |
| 63 | [EE Times](https://www.eetimes.com/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (10 found) |
| 64 | [SemiWiki](https://semiwiki.com/feed/) | OK | 5 | unranked | 07:51 | feed, items from the last 168 h (5 found) |
| 65 | [Canary Media](https://www.canarymedia.com/rss.rss) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (14 found) |
| 66 | [Electrek](https://electrek.co/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (76 found) |
| 67 | [CleanTechnica](https://cleantechnica.com/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (45 found) |
| 68 | [EIA Today in Energy](https://www.eia.gov/rss/todayinenergy.xml) | OK | 1 | unranked | 07:51 | feed, items from the last 168 h (1 found) |
| 69 | [Modern Retail](https://www.modernretail.co/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (10 found) |
| 70 | [Retail Dive](https://www.retaildive.com/feeds/news/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (10 found) |
| 71 | [Digital Commerce 360](https://www.digitalcommerce360.com/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (8 found) |
| 72 | [GamesIndustry.biz](https://www.gamesindustry.biz/feed) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (35 found) |
| 73 | [Game Developer](https://www.gamedeveloper.com/rss.xml) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (18 found) |
| 74 | [UploadVR](https://www.uploadvr.com/rss/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (15 found) |
| 75 | [TechCrunch Enterprise](https://techcrunch.com/category/enterprise/feed/) | OK | 4 | unranked | 07:51 | feed, items from the last 168 h (4 found) |
| 76 | [EdSurge](https://www.edsurge.com/articles_rss) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (7 found) |
| 77 | [Class Central](https://www.classcentral.com/report/feed/) | OK | 2 | unranked | 07:51 | feed, items from the last 168 h (2 found) |
| 78 | [Nieman Lab](https://www.niemanlab.org/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (30 found) |
| 79 | [Tubefilter](https://www.tubefilter.com/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (12 found) |
| 80 | [SpaceNews](https://spacenews.com/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (7 found) |
| 81 | [NASA news releases](https://www.nasa.gov/news-release/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (10 found) |
| 82 | [TechCrunch Transportation](https://techcrunch.com/category/transportation/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (9 found) |
| 83 | [EFF Deeplinks](https://www.eff.org/rss/updates.xml) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (10 found) |
| 84 | [European Commission press corner](https://ec.europa.eu/commission/presscorner/api/rss?language=en) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (10 found) |
| 85 | [9to5Mac](https://9to5mac.com/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (100 found) |
| 86 | [Android Police](https://www.androidpolice.com/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (10 found) |
| 87 | [Tech.eu](https://tech.eu/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (20 found) |
| 88 | [Sifted](https://sifted.eu/feed) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (24 found) |
| 89 | [GitHub · young repos tagged robotics](https://github.com/topics/robotics) | OK | 10 | ranked | 07:51 | GitHub search API: topic:robotics, created in the last 90 days, 50+ stars, licence and description stated |
| 90 | [GitHub · young repos tagged bioinformatics](https://github.com/topics/bioinformatics) | OK | 10 | ranked | 07:51 | GitHub search API: topic:bioinformatics, created in the last 90 days, 50+ stars, licence and description stated |
| 91 | [GitHub · young repos tagged fintech](https://github.com/topics/fintech) | OK | 8 | ranked | 07:51 | GitHub search API: topic:fintech, created in the last 90 days, 50+ stars, licence and description stated |
| 92 | [CoinGecko · trending coins (searches, 24 h)](https://www.coingecko.com/en/highlights/trending-crypto) | OK | 15 | ranked | 07:51 | public API search/trending (ranked by CoinGecko search activity) |
| 93 | [CoinGecko · top 15 by market cap](https://www.coingecko.com/) | OK | 15 | unranked | 07:51 | public API coins/markets, USD |
| 94 | [bioRxiv and medRxiv · newest preprints](https://www.biorxiv.org/) | OK | 16 | unranked | 07:51 | public details API, first preprints posted 2026-12-16 to 2026-12-17 |
| 95 | [Launch Library 2 · next orbital launches](https://thespacedevs.com/llapi) | OK | 10 | unranked | 07:51 | Launch Library 2 public API (The Space Devs), next 10 launches |
| 96 | [Google · Gemini blog](https://blog.google/products/gemini/rss/) | OK | 5 | unranked | 07:51 | feed, items from the last 336 h (20 found) |
| 97 | [Microsoft Source · AI](https://news.microsoft.com/source/topics/ai/feed/) | OK | 0 | unranked | 07:51 | feed, items from the last 336 h (0 found) |
| 98 | [NVIDIA blog](https://blogs.nvidia.com/feed/) | OK | 5 | unranked | 07:51 | feed, items from the last 336 h (5 found) |
| 99 | [AWS Machine Learning blog](https://aws.amazon.com/blogs/machine-learning/feed/) | OK | 5 | unranked | 07:51 | feed, items from the last 336 h (20 found) |
| 100 | [Apple Machine Learning Research](https://machinelearning.apple.com/rss.xml) | OK | 5 | unranked | 07:51 | feed, items from the last 336 h (9 found) |
| 101 | [ElevenLabs blog](https://elevenlabs.io/blog/rss.xml) | OK | 5 | unranked | 07:51 | feed, items from the last 336 h (49 found) |
| 102 | [Anthropic · newsroom (public sitemap)](https://www.anthropic.com/news) | OK | 8 | unranked | 07:51 | public sitemap.xml, news pages changed in the last 14 days; titles and summaries from each page's own meta tags (8 of… |
| 103 | [Google News · Anthropic](https://news.google.com/search?q=%22Anthropic%22+OR+%22Claude+AI%22&hl=en-US&gl=US&ceid=US%3Aen) | Skipped | 0 | unranked | 07:51 | HTTP 429 (rate limited) |
| 104 | [Google News · OpenAI](https://news.google.com/search?q=%22OpenAI%22&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 40 of 40 headlines name the subject |
| 105 | [Google News · Google DeepMind & Gemini](https://news.google.com/search?q=%22Google+DeepMind%22+OR+%22Gemini%22+Google+AI&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 40 of 40 headlines name the subject |
| 106 | [Google News · Meta AI](https://news.google.com/search?q=%22Meta+AI%22+OR+%22Meta+Superintelligence%22+OR+%22Llama%22+Meta&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 38 of 40 headlines name the subject |
| 107 | [Google News · Microsoft AI](https://news.google.com/search?q=%22Microsoft+AI%22+OR+%22Microsoft+Copilot%22&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 30 of 40 headlines name the subject |
| 108 | [Google News · xAI](https://news.google.com/search?q=%22xAI%22+Musk+AI&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 29 of 34 headlines name the subject |
| 109 | [Google News · Mistral AI](https://news.google.com/search?q=%22Mistral+AI%22&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 38 of 40 headlines name the subject |
| 110 | [Google News · Cohere](https://news.google.com/search?q=%22Cohere%22+AI&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 11 of 27 headlines name the subject |
| 111 | [Google News · NVIDIA](https://news.google.com/search?q=Nvidia+AI&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 37 of 40 headlines name the subject |
| 112 | [Google News · Amazon & AWS](https://news.google.com/search?q=%22Amazon%22+AI+%28Bedrock+OR+Nova+OR+AWS%29&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 37 of 40 headlines name the subject |
| 113 | [Google News · Apple](https://news.google.com/search?q=%22Apple+Intelligence%22+OR+%22Apple+AI%22&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 33 of 39 headlines name the subject |
| 114 | [Google News · DeepSeek](https://news.google.com/search?q=DeepSeek&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 24 of 40 headlines name the subject |
| 115 | [Google News · Qwen & Alibaba](https://news.google.com/search?q=Qwen+OR+%22Alibaba%22+AI+model&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 29 of 40 headlines name the subject |
| 116 | [Google News · Moonshot AI (Kimi)](https://news.google.com/search?q=%22Moonshot+AI%22+OR+Kimi+AI&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 11 of 40 headlines name the subject |
| 117 | [Google News · Zhipu (Z.ai, GLM)](https://news.google.com/search?q=Zhipu+OR+%22Z.ai%22+GLM&hl=en-US&gl=US&ceid=US%3Aen) | OK | 4 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 4 of 39 headlines name the subject |
| 118 | [Google News · Perplexity](https://news.google.com/search?q=%22Perplexity+AI%22+OR+%22Perplexity%22+Comet&hl=en-US&gl=US&ceid=US%3Aen) | OK | 2 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 2 of 3 headlines name the subject |
| 119 | [Google News · Hugging Face](https://news.google.com/search?q=%22Hugging+Face%22&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 22 of 40 headlines name the subject |
| 120 | [Google News · Stability AI](https://news.google.com/search?q=%22Stability+AI%22&hl=en-US&gl=US&ceid=US%3Aen) | OK | 5 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only); 5 of 10 headlines name the subject |
| 121 | [Anthropic status · incidents (last 72 h)](https://status.anthropic.com) | OK | 0 | unranked | 07:51 | Statuspage public API |
| 122 | [OpenAI status · incidents (last 72 h)](https://status.openai.com) | OK | 5 | unranked | 07:51 | Statuspage public API |
| 123 | [Mistral AI status · incidents (last 72 h)](https://status.mistral.ai) | OK | 0 | unranked | 07:51 | Statuspage public API |
| 124 | [Cohere status · incidents (last 72 h)](https://status.cohere.com) | OK | 0 | unranked | 07:51 | Statuspage public API |
| 125 | [Perplexity status · incidents (last 72 h)](https://status.perplexity.com) | OK | 0 | unranked | 07:51 | Statuspage public API |
| 126 | [ElevenLabs status · incidents (last 72 h)](https://status.elevenlabs.io) | OK | 0 | unranked | 07:51 | Statuspage public API |
| 127 | [GitHub releases · AI lab SDKs and tools (last 14 days)](https://github.com/) | OK | 24 | unranked | 07:51 | public releases.atom feeds of 16 lab repositories, up to 2 releases each |
| 128 | [OpenRouter · models added by the big labs (last 60 days)](https://openrouter.ai/models) | OK | 29 | unranked | 07:51 | public models API, models whose id starts with a tracked lab, newest first |
| 129 | [Hugging Face · newest open-weight models from the big labs (last 30 days)](https://huggingface.co/models?sort=created) | OK | 34 | unranked | 07:51 | Hub API, newest models of 16 lab organisations |
| 130 | [LMArena · text leaderboard](https://lmarena.ai/leaderboard/text) | OK | 15 | unranked | 07:51 | LMArena leaderboard dataset on Hugging Face (CC BY 4.0), 'text' overall, published 2026-12-15 |
| 131 | [LMArena · text-to-image leaderboard](https://lmarena.ai/leaderboard/text-to-image) | OK | 10 | unranked | 07:51 | LMArena leaderboard dataset on Hugging Face (CC BY 4.0), 'text_to_image' overall, published 2026-12-16 |
| 132 | [LMArena · text-to-video leaderboard](https://lmarena.ai/leaderboard/text-to-video) | OK | 10 | unranked | 07:51 | LMArena leaderboard dataset on Hugging Face (CC BY 4.0), 'text_to_video' overall, published 2026-12-16 |
| 133 | [Google News · AI media (Sora, Veo, Runway)](https://news.google.com/search?q=Sora+OpenAI+video+OR+%22Google+Veo%22+OR+%22Runway%22+AI+video&hl=en-US&gl=US&ceid=US%3Aen) | OK | 3 | unranked | 07:51 | Google News RSS search, last 72 h, newest first (headline and outlet only); 3 of 9 headlines name the subject |
| 134 | [Google News · AI media (Luma, Pika, Kling)](https://news.google.com/search?q=%22Luma+AI%22+OR+%22Pika%22+AI+video+OR+%22Kling%22+AI&hl=en-US&gl=US&ceid=US%3Aen) | OK | 7 | unranked | 07:51 | Google News RSS search, last 72 h, newest first (headline and outlet only); 7 of 8 headlines name the subject |
| 135 | [Google News · AI media (Hailuo, Higgsfield, Midjourney)](https://news.google.com/search?q=Hailuo+OR+MiniMax+video+OR+Higgsfield+OR+Midjourney&hl=en-US&gl=US&ceid=US%3Aen) | OK | 10 | unranked | 07:51 | Google News RSS search, last 72 h, newest first (headline and outlet only); 31 of 40 headlines name the subject |
| 136 | [Google News · AI media (FLUX, ElevenLabs, Suno)](https://news.google.com/search?q=%22Black+Forest+Labs%22+OR+FLUX+image+model+OR+ElevenLabs+OR+Suno&hl=en-US&gl=US&ceid=US%3Aen) | OK | 8 | unranked | 07:51 | Google News RSS search, last 72 h, newest first (headline and outlet only); 8 of 33 headlines name the subject |
| 137 | [Google News · AI media (Udio, HeyGen, Synthesia)](https://news.google.com/search?q=Udio+OR+HeyGen+OR+Synthesia+OR+%22Nano+Banana%22&hl=en-US&gl=US&ceid=US%3Aen) | OK | 10 | unranked | 07:51 | Google News RSS search, last 72 h, newest first (headline and outlet only); 16 of 40 headlines name the subject |
| 138 | [Hugging Face · trending video, image and audio models](https://huggingface.co/models?sort=trending) | OK | 30 | unranked | 07:51 | Hub API sort=trendingScore, top 6 for each of text-to-video, image-to-video, text-to-image, text-to-speech… |
| 139 | [The Decoder](https://the-decoder.com/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (10 found) |
| 140 | [TechCrunch · AI](https://techcrunch.com/category/artificial-intelligence/feed/) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (20 found) |
| 141 | [MIT Technology Review · AI](https://www.technologyreview.com/topic/artificial-intelligence/feed) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (8 found) |
| 142 | [Import AI](https://importai.substack.com/feed) | OK | 0 | unranked | 07:51 | feed, items from the last 168 h (0 found) |
| 143 | [Latent Space](https://www.latent.space/feed) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (10 found) |
| 144 | [Ben's Bites](https://www.bensbites.com/feed) | OK | 2 | unranked | 07:51 | feed, items from the last 168 h (2 found) |
| 145 | [Last Week in AI](https://lastweekin.ai/feed) | OK | 0 | unranked | 07:51 | feed, items from the last 168 h (0 found) |
| 146 | [TLDR AI](https://tldr.tech/api/rss/ai) | OK | 4 | unranked | 07:51 | feed, items from the last 168 h (4 found) |
| 147 | [The Rundown AI](https://www.therundown.ai/feed) | OK | 6 | unranked | 07:51 | feed, items from the last 168 h (8 found) |
| 148 | [Interconnects](https://www.interconnects.ai/feed) | OK | 3 | unranked | 07:51 | feed, items from the last 168 h (3 found) |
| 149 | [CNBC · top news](https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=100003114) | OK | 8 | unranked | 07:51 | feed, items from the last 36 h (30 found) |
| 150 | [CNBC · markets](https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=20910258) | OK | 5 | unranked | 07:51 | feed, items from the last 36 h (5 found) |
| 151 | [CNBC · technology](https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=19854910) | OK | 8 | unranked | 07:51 | feed, items from the last 36 h (29 found) |
| 152 | [MarketWatch · top stories](https://feeds.content.dowjones.io/public/rss/mw_topstories) | OK | 8 | unranked | 07:51 | feed, items from the last 36 h (10 found) |
| 153 | [Bloomberg · markets](https://feeds.bloomberg.com/markets/news.rss) | OK | 8 | unranked | 07:51 | feed, items from the last 36 h (20 found) |
| 154 | [Bloomberg · technology](https://feeds.bloomberg.com/technology/news.rss) | OK | 8 | unranked | 07:51 | feed, items from the last 36 h (19 found) |
| 155 | [Bloomberg · economics](https://feeds.bloomberg.com/economics/news.rss) | OK | 8 | unranked | 07:51 | feed, items from the last 36 h (20 found) |
| 156 | [Financial Times · home](https://www.ft.com/rss/home) | OK | 8 | unranked | 07:51 | feed, items from the last 36 h (9 found) |
| 157 | [Financial Times · technology](https://www.ft.com/technology?format=rss) | OK | 8 | unranked | 07:51 | feed, items from the last 36 h (25 found) |
| 158 | [New York Times · business](https://rss.nytimes.com/services/xml/rss/nyt/Business.xml) | OK | 8 | unranked | 07:51 | feed, items from the last 36 h (35 found) |
| 159 | [New York Times · technology](https://rss.nytimes.com/services/xml/rss/nyt/Technology.xml) | OK | 8 | unranked | 07:51 | feed, items from the last 36 h (23 found) |
| 160 | [BBC · business](https://feeds.bbci.co.uk/news/business/rss.xml) | OK | 8 | unranked | 07:51 | feed, items from the last 36 h (28 found) |
| 161 | [The Guardian · business](https://www.theguardian.com/uk/business/rss) | OK | 8 | unranked | 07:51 | feed, items from the last 36 h (24 found) |
| 162 | [The Economist · finance and economics](https://www.economist.com/finance-and-economics/rss.xml) | OK | 5 | unranked | 07:51 | feed, items from the last 168 h (5 found) |
| 163 | [The Information](https://www.theinformation.com/feed) | OK | 8 | unranked | 07:51 | feed, items from the last 72 h (20 found) |
| 164 | [Crunchbase News](https://news.crunchbase.com/feed/) | OK | 4 | unranked | 07:51 | feed, items from the last 72 h (4 found) |
| 165 | [TechCrunch · venture](https://techcrunch.com/category/venture/feed/) | OK | 5 | unranked | 07:51 | feed, items from the last 72 h (5 found) |
| 166 | [European Central Bank · press](https://www.ecb.europa.eu/rss/press.html) | OK | 4 | unranked | 07:51 | feed, items from the last 168 h (4 found) |
| 167 | [Federal Reserve · press releases](https://www.federalreserve.gov/feeds/press_all.xml) | OK | 4 | unranked | 07:51 | feed, items from the last 168 h (4 found) |
| 168 | [Google News · funding rounds and acquisitions](https://news.google.com/search?q=startup+raises+funding+round+OR+tech+acquisition+acquires&hl=en-US&gl=US&ceid=US%3Aen) | OK | 10 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only) |
| 169 | [Google News · IPOs and layoffs](https://news.google.com/search?q=tech+IPO+shares+debut+OR+tech+layoffs+job+cuts&hl=en-US&gl=US&ceid=US%3Aen) | OK | 10 | unranked | 07:51 | Google News RSS search, last 48 h, newest first (headline and outlet only) |
| 170 | [FRED · US markets and rates (St. Louis Fed)](https://fred.stlouisfed.org/) | OK | 6 | unranked | 07:52 | fredgraph.csv, last two published observations (FRED publishes with a delay of one or more days) |
| 171 | [ECB · euro reference rate (USD)](https://data.ecb.europa.eu/data/datasets/EXR) | OK | 1 | unranked | 07:51 | ECB Data Portal API, daily euro foreign exchange reference rate |
| 172 | [GitHub trending · this month](https://github.com/trending?since=monthly) | OK | 17 | ranked | 07:51 | 17 repos in the order GitHub shows them |
| 173 | [GitHub · most-starred repos created in the last 30 days](https://docs.github.com/en/rest/search/search#search-repositories) | OK | 25 | ranked | 07:51 | GitHub search API, created since 2026-11-18, sorted by stars; 25 repos that state a licence and a description |
| 174 | [GitHub · most-starred repos created in the last 365 days](https://docs.github.com/en/rest/search/search#search-repositories) | OK | 25 | ranked | 07:51 | GitHub search API, created since 2025-12-18, sorted by stars; 25 repos that state a licence and a description |
| 175 | [Hacker News · best of the last 30 days](https://news.ycombinator.com/best) | OK | 20 | ranked | 07:51 | Algolia HN API, stories from the last 30 days with 500+ points, sorted by points |
| 176 | [Hacker News · best of the last 365 days](https://news.ycombinator.com/best) | OK | 20 | ranked | 07:51 | Algolia HN API, stories from the last 365 days with 1,500+ points, sorted by points |
| 177 | [Dev.to · top this month](https://dev.to/top/month) | OK | 15 | ranked | 07:51 | Forem API top=30 |
| 178 | [Dev.to · top this year](https://dev.to/top/year) | OK | 15 | ranked | 07:51 | Forem API top=365 |
| 179 | [Hugging Face · papers of the week](https://huggingface.co/papers) | OK | 20 | ranked | 07:51 | daily_papers API week=2026-W51, sorted by community upvotes |
| 180 | [Hugging Face · papers of the month](https://huggingface.co/papers) | OK | 20 | ranked | 07:51 | daily_papers API month=2026-12, sorted by community upvotes |
| — | X trends | OK | — | — | — | reused the X trend tables stored in today's archive (no new X call) |
| — | Licence, topics and age for trending repos | OK | — | — | — | licence and topics added for 70 of 70 repos via the GitHub search API |
