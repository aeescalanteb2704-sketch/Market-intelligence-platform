# Costs, Pricing Benchmarks, and Legal / Privacy / Trust Risks: Luxury In-Home Wardrobe Digitization and Virtual Try-On "Magic Mirror" (as of 29 Nov 2026)

Method note for the report writer. Prices are in USD unless another currency is shown. "Retrieved Nov 2026" means the listing showed no date and was seen in search results on 29 Nov 2026. Two limits shaped these notes. First, the web-search budget shared by all agents ran out partway through. Second, the session's network allowlist blocked direct page fetches for almost every host: dicellolevitt.com, news.bloomberglaw.com, classaction.org, eur-lex.europa.eu, artificialintelligenceact.eu, aws.amazon.com, insureon.com, iii.org, cepro.com, javelin-tech.com, notebookcheck.net, servethehome.com and help.fashn.ai all failed. As a result, many figures come from search-engine summaries of the cited pages rather than full reads, and the security, insurance and IP sections rely more on primary law than on commentary. A † marks a citation to primary legal text (statute, regulation or judgment) that I cited from the official source based on prior knowledge of its content and did not re-open in this session. Verify those before relying on them. This is not legal advice. Demand sizing and competitor product features are out of scope.

---

## 1. Hardware BOM benchmarks (2026): full-length displays, mirror glass, depth/RGB cameras, edge GPUs, premium 3D devices

### Takeaway
At Nov-2026 prices, a 2D smart mirror costs roughly US$7k–$29k in core hardware plus install. That covers a 98–100" panel or portrait-rated 98" signage display, 1–3 depth cameras and a local GPU, but excludes two-way glass, millwork and the host PC, which are quoted per job. Compute is the most volatile line item. In 2026, memory shortages pushed DGX Spark up 18–74% and the RTX PRO 6000 up 55–87%, and the RTX 5090 now sells at roughly 1.8–2.3× MSRP. Purchasable "3D" options cost $20k (Looking Glass 86" HLD list price) to $29k–$65k (Proto life-size units). HP Dimension ($24,999 plus a separate Beam license) is an enterprise telepresence product, not a mirror.

### Cited Findings
**Large-format displays**
- Samsung QM98C / "QMC Series 98" (LH98QMCEBGCXZA) is 98" 4K commercial signage that supports portrait mode with uniform bezels. Prices (retrieved Nov 2026, undated): Samsung US $6,350, with financing at $199.99/month for 24 months; SHI MSRP $8,999; Zones $7,499; AVI-SPL shop $8,350; CDW snapshots of $5,450 and $8,898.99 — [Samsung US](https://www.samsung.com/us/business/displays/4k-uhd/qm-series/qmc-series-98-lh98qmcebgcxza); [SHI](https://www.shi.com/product/48724400/98-INCH-COMMERCIAL-4K-UHD-DISPLAY-500-NIT); [Zones](https://www.zones.com/site/product/index.html?id=29239150); [AVI-SPL shop](https://shop.avispl.com/products/samsung-qm98c-98-full-hd-smart-commercial-signage-display); [CDW](https://cdw.com/product/samsung-qm98c-qmc-series-98-class-97.5-viewable-led-backlit-lcd-displ/8058795); [B&H](https://www.bhphotovideo.com/c/product/1854040-REG/samsung_qm98c_98_uhd_4k.html)
- Consumer 98–100" TVs in 2026 (many sources are affiliate or SEO sites, so confidence is low and figures conflict):
  - TCL 98" Q-Series QLED: $898 at Walmart, a sale price checked 13 Nov 2026 — [Android Headlines](https://www.androidheadlines.com/?p=1324449)
  - TCL 98QM6K: about $1,500–$2,200 street — [smarttvs.org](https://smarttvs.org/best-100-inch-tv-2026/)
  - Hisense 100U7SG: about $2,500; Hisense 100U8QG: about $2,798–$3,000 — [knowledgelib](https://knowledgelib.io/consumer-electronics/tv/98-inch-tvs/2026); [smarttvs.org](https://smarttvs.org/best-100-inch-tv-2026/)
  - Samsung QN80F 100": $4,229.99 (Jul 2025); QN80H 100": $5,497.99 (Apr 2026) — [Smartprix US](https://us.smartprix.com/tvs/100-inch-tv-price-list)

**Mirror-TV and two-way-mirror makers**
- Séura:
  - The May-2024 MSRP sheet lists an 18"×60" full-length lighted mirror with no TV at $1,199. Custom options are priced separately and quotes are available — [Séura MSRP sheet](https://storage.googleapis.com/wp-stateless/2023/06/Seura-Price-Sheet-MSRP.pdf)
  - A framed entertainment TV mirror is listed at $5,999 and is quote-based. A third-party listing shows a 55" Entertainment TV Mirror at $7,999.99. A vanity TV mirror (21"–32" screen) is listed at $3,501 — [Séura framed TV mirrors](https://seura.com/products/entertainment-tv-mirrors); [Home Technology Review](https://hometechnologyreview.com/product/seura-seura-55-entertainment-tv-mirror/); [Séura vanity](https://seura.com/products/vanity-mirrors)
  - Séura's contract division offers custom mirror size, TV placement and more than 100 frames, plus "TV Mirror Walls" — [Séura Contract](https://contract.seura.com/products/tv-mirror-wall)
- Electric Mirror (hospitality-grade lighted mirrors with small embedded 15–21.5" TVs), retailer prices retrieved Nov 2026:
  - Silhouette 36"×42" with 15" TV: $4,125; Silhouette 60"×42" with 21" TV: $4,923.75 — [LBC Lighting](https://www.lbclighting.com/collections/all/products/electric-mirror-silhouette-60-x-42-lighted-mirror-tv-with-21-tv)
  - Integrity 21.5": regular $6,339.60, sale $5,547.15 — [PerfectMakeupMirrors](https://www.perfectmakeupmirrors.com/products/electric-mirror-integrity-tv-lighted-mirror-215-6-sizes)
  - Loft with 15.6" TV: $4,435, or $3,592.35 at another retailer — [Lighting Gallery](https://thelighting-gallery.com/products/electric-mirror-mirror-tvs-loft-with-15-6-tv); [Premier Bidets](https://premierbidets.com/products/electric-mirror-loft-led-lighted-mirror-tv)
  - For comparison, a generic 32" bathroom "magic mirror" TV costs $997.50 — [Walmart](https://www.walmart.com/ip/Elecsung-32-inch-Smart-Touch-Panel-Bathroom-Waterproof-LED-TV-Magic-Mirror-Television-Touchscreen-1080P-New/291339231)

**Depth and RGB cameras**
- Orbbec Femto Bolt (1MP iToF depth plus 4K RGB, marketed as a replacement for the Azure Kinect DK): $418 at the official store. Resellers charge $548–$577 (eBay), £443.08 (RobotShop UK) and €562.95 (openElab) — [Orbbec store](https://store.orbbec.com/products/Femto-Bolt); [RobotShop UK](https://uk.robotshop.com/products/orbbec-femto-bolt-3d-vision-device)
- RealSense status:
  - Spun out of Intel as a standalone company in July 2025 with a $50M Series A. Intel Capital and MediaTek Innovation Fund participated, and the CEO is Nadav Orbach (a former Intel VP). The first new product is the D555 PoE stereo camera — [TechCrunch](https://techcrunch.com/2025/07/11/realsense-spins-out-of-intel-to-scale-its-stereoscopic-imaging-technology); [Tom's Hardware](https://www.tomshardware.com/tech-industry/realsense-completes-spin-out-from-intel-gets-usd50-million-in-funding-from-intel-capital-and-mediatek); [PCWorld](https://www.pcworld.com/article/2846867/realsenses-depth-camera-tech-spins-off-from-intel.html)
  - Intel Capital's release frames the company's focus as "robotics and biometrics". RealSense claims its cameras are in 60% of autonomous mobile robots and humanoids; this is a company claim — [Intel Capital](https://www.intelcapital.com/realsense-completes-spin-out-from-intel-raises-50-million-to-accelerate-ai-powered-vision-for-robotics-and-biometrics/)

**Edge GPUs and AI computers**
- NVIDIA GeForce RTX 5090 (launch MSRP $1,999 / €2,099):
  - US: the Founders Edition was seen at $3,695 at Newegg, and other retail cards around $3,700 — [Wccftech](https://wccftech.com/nvidia-geforce-rtx-5090-founders-edition-jumps-to-3695-usd-newegg-almost-double-msrp/amp/); [Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/usd3-700-rtx-5090-gpus-have-found-new-homes-after-sitting-on-us-retailers-shelves)
  - EU: street prices exceed €5,000 in Germany, about 136% above EU MSRP across ten tracked markets — [Guru3D](https://www.guru3d.com/story/geforce-rtx-5090-street-prices-in-eu-now-exceed/); [TechSpot](https://www.techspot.com/news/110765-5000-rtx-5090-new-reports-warn-steep-gpu.html)
  - Aggregator figures (lower confidence): an average of $3,658 across 179 US listings (May 2026), about $4,500 for the cheapest new card (Sept 2026), and $4,299–$10,000 in a mid-October 2026 roundup. Memory supply is cited as the cause but has not been confirmed by board partners — [tech-insider](https://tech-insider.org/rtx-5090-shortage-price-surge-2026/); [HWBusters](https://hwbusters.com/?p=120550)
- NVIDIA RTX PRO 6000 Blackwell Workstation Edition (96GB):
  - About $8,565 at the March 2025 launch listing — [Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/nvidia-rtx-pro-6000-blackwell-gpu-is-listed-for-usd8-565-at-us-retailer-26-percent-more-expensive-than-the-last-gen-rtx-6000-ada)
  - $13,250 on NVIDIA's marketplace by mid-2026, about 55% above MSRP — [Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/nvidia-raises-rtx-pro-6000-blackwell-gpu-pricing-to-usd13-250-55-percent-increase-over-msrp-in-a-years-time)
  - Later $16,000 on the NVIDIA US marketplace, marked unavailable; Newegg had it at $12,099.99. TechSpot measures from a $7,600 pre-order baseline — [igor'sLAB](https://www.igorslab.de/en/nvidia-rtx-pro-6000-blackwell-16000-dollar-96-gb-workstation-gpu-price-increase/); [TechSpot](https://techspot.com/news/113460-nvidia-raises-rtx-pro-6000-blackwell-price-staggering.html)
- NVIDIA DGX Spark (GB10, 128GB):
  - The Founders Edition rose from $3,999 to $4,699 on 23 Feb 2026 in all regions, with existing orders honoured — [Tom's Hardware](https://www.tomshardware.com/desktops/mini-pcs/nvidia-dgx-spark-gets-18-percent-price-increase-as-memory-shortages-bite-founders-edition-now-usd4-699-up-from-usd3-999); [NVIDIA forum](https://forums.developer.nvidia.com/t/2-23-2026-price-change-announcement/361713)
  - It was later reported at $6,950, with a new 64GB model from $4,999 (23 Oct 2026). The exact date of the $6,950 change is unconfirmed — [ServeTheHome](https://servethehome.com/nvidia-dgx-spark-64gb-launched-and-big-128gb-gb10-price-increases)
  - OEM GB10 systems (Dell, Lenovo and others) are priced separately — [NVIDIA forum](https://forums.developer.nvidia.com/t/dgx-spark-price-increase/361640)
- NVIDIA Jetson AGX Thor:
  - The developer kit launched at $3,499 (Aug 2025), and the T5000 module at $2,999 in 1k-unit quantities — [NVIDIA newsroom](https://nvidianews.nvidia.com/news/nvidia-blackwell-powered-jetson-thor-now-available-accelerating-the-age-of-general-robotics)
  - Notebookcheck later reported the dev kit at $5,499 (date unconfirmed). Listings range from $2,799 (an Amazon deal, 27 Nov 2025) to $6,629 (Waveshare) — [Notebookcheck](https://www.notebookcheck.net/Nvidia-quietly-increases-Jetson-prices-by-up-to-101.1348323.0.html); [Slickdeals](https://slickdeals.net/f/18875800-2799-nvidia-jetson-agx-thor-developer-kit-at-amazon); [Waveshare](https://www.waveshare.com/product/ai/boards-kits/jetson-orin/jetson-agx-thor-developer-kit.htm)

**Complete premium 3D devices**
- Proto:
  - Proto's two life-size "hologram box" models, Epic and Luma, cost $29,000–$65,000 (a range covering both; undated) — [Entrepreneur](https://entrepreneur.com/business-news/proto-hologram-boxes-project-3d-images-like-the-jetsons/480494)
  - Epic is 87.5" (222 cm) tall and weighs 421 lb (191 kg). Pricing is quote-based — [Proto Epic sales sheet](https://protohologram.com/wp-content/uploads/2022/11/Proto_Epic_Sales_Sheet.pdf)
- HP Dimension with Google Beam (65" 3D telepresence): $24,999, with the Google Beam license sold separately at an undisclosed price. Available to select enterprise customers from late 2025; Beam supports 1:1 calls, and the unit also works with Zoom Rooms and Google Meet — [HP press release](https://www.hp.com/us-en/newsroom/press-releases/2025/hp-dimension-with-google-beam-at-infocomm-2025.html); [Tom's Guide](https://www.tomsguide.com/computing/video-conferencing/hp-unveils-its-65-inch-google-beam-display-heres-how-much-the-3d-video-conference-setup-costs)
- Looking Glass Hololuminescent Display (HLD):
  - List prices: $2,000 (16" FHD), $4,000 (27" 4K) and $20,000 (86"); the 16" and 27" ship May 2026 — [Looking Glass HLD](https://lookingglassfactory.com/hld-overview)
  - Promotional prices: the 16" from $1,500; the 86" at an $18,000 sale price, or a $15,000 pre-order total with a $3,000 reservation — [Tom's Hardware](https://www.tomshardware.com/monitors/looking-glass-demos-hololuminescent-display-monitors-sizes-range-from-16-to-85-inches-starting-at-usd1-500); [Looking Glass store](https://checkout.lookingglassfactory.com/products/hld-86); [Looking Glass blog](https://blog.lookingglassfactory.com/introducing-the-86-hololuminescent-display-pre-orders-open-today/)
  - The store's "$10,000 27-inch" item appears to be the older 27" Light Field Display, not the HLD — [Looking Glass store](https://checkout.lookingglassfactory.com)

### Inferences
- Indicative hardware BOM per install (Nov-2026 prices; my synthesis of the findings above):

| Line item | Tier A: consumer-panel smart mirror | Tier B: portrait-rated commercial mirror | Tier C: 3D/light-field showpiece |
|---|---|---|---|
| Display | 98–100" consumer TV, $900–$5,500 | Samsung QM98C 98", $5,450–$8,999 | Looking Glass 86" HLD, $15k–$20k, or Proto, $29k–$65k |
| Two-way glass, frame, millwork | Quote (gap); Séura's $1,199 full-length lighted mirror is a rough floor for mirror hardware | Quote (Séura/Electric Mirror contract) | Usually n/a |
| Cameras | 1–2× Femto Bolt, $418–$836 | 2–3× Femto Bolt, $836–$1,254 | 2–3×, $836–$1,254 |
| Edge compute | RTX 5090 card, about $3.7k–$4.5k (plus host PC, a gap), or DGX Spark, $4,699–$6,950 | RTX 5090, or RTX PRO 6000 at $12.1k–$16k (plus host) | As Tier B |
| Install labor (Section 5 rates) | 16–24 h × $107–$114/h ≈ $1.7k–$2.75k | Same | 24–40 h ≈ $2.6k–$4.6k |
| Core subtotal (excluding glass, millwork, host PC) | ≈ $6.7k–$16k | ≈ $11.7k–$29k | ≈ $22k–$87k |

- The fixed hardware price is the main pricing risk. GPU and AI-box prices rose sharply within 2026, and the drivers are structural (memory). Client contracts should carry hardware price-escalation or pass-through clauses, and hardware should be locked at order rather than at install.
- Consumer TVs are much cheaper than portrait-rated commercial signage but may not be rated for portrait orientation or for long daily on-time (I could not verify warranty terms). For a premium service, a commercial portrait-capable panel (QM98C class) is the safer default.
- None of the "premium 3D" devices is a mirror. Proto's 421-lb, 87.5"-tall booth also brings in-home logistics problems (floor loading, door clearance). Looking Glass's 86" HLD at $15k–$20k is the most realistic purchasable "3D wow" option. The HP/Beam unit is a 1:1 telepresence product with an unpriced license, a poor fit for a mirror.
- Femto Bolt cameras at $418 are cheap enough to run 2–3 per mirror. Camera cost is negligible next to compute and display.

### Gaps
- No 2026 prices found for machine-vision cameras (Basler, Teledyne FLIR/Lucid) or for RealSense D4xx/D555 units. Search budget ran out.
- No public price exists for a truly full-length (about 98") two-way mirror TV from Séura or Electric Mirror; both are custom-quote. No per-square-foot cost for two-way mirror glass was found.
- Not researched: 8K and OLED 97–100" options (such as LG 97" OLED and Samsung 8K), and consumer-TV portrait-mode warranty terms.
- Host-PC cost around an RTX 5090 was not sourced; memory price inflation also affects DRAM and SSD costs.

---

## 2. Capture kit costs: scanners, rigs, fabric analyzers, software licenses

### Takeaway
Scanning hardware ranges from about $5k (EinScan H2) to about $35k–$38k (Artec Leo), with about $20k (Artec Eva) and $26k–$29k (EinScan Libre) in between. Software is cheap for a startup: RealityScan is free under $1M revenue, Polycam Business costs $400/user/year and Browzwear Freelancer $750/year. However, the fabric-physics tools (CLO Fabric Kit, Browzwear FAB) are sold only alongside business or enterprise licenses at quoted prices. Rigs, turntables, dress forms and lighting were not priced.

### Cited Findings
- Artec:
  - Eva: $19,800 (Javelin list); MatterHackers shows "starting at" $9,900 (unclear whether that is Eva Lite or a promotion); a new unit costs about €12,418 from a third party (eBay) — [Javelin price list](https://www.javelin-tech.com/3d/3d-scanners/artec-3d-scanner-price-list/); [MatterHackers Eva Lite](https://matterhackers.com/store/l/artec-eva-lite-3d-scanner)
  - Leo: $34,800 and $38,300 in two MatterHackers listings; Javelin shows "Contact us" — [MatterHackers Leo](https://www.matterhackers.com/store/l/artec-leo-3d-scanner/sk/M7ARZJX8); [MatterHackers Leo Premium Pack](https://www.matterhackers.com/store/l/artec-leo-premium-pack/sk/MY5TQJ0S)
  - A trade-in offer gave up to €5,000 / $5,000 off a Leo or Spider II for Eva or Eva Lite owners from 19 Jun to 31 Oct 2026 (now expired) — [Artec trade-in terms](https://www.artec3d.com/eva-trade-in)
- Shining 3D EinScan:
  - H2 (handheld hybrid): $5,299 list (MatterHackers) and $4,999 (Top3DShop); £4,545 excluding VAT (3DGBIRE); £5,253 (RS UK); €4,999 excluding tax (Makerpoint) — [MatterHackers](https://www.matterhackers.com/store/l/einscan-h2-handheld-hybrid-3d-scanner); [Top3DShop](https://top3dshop.com/product/shining-3d-einscan-h-3d-scanner); [3DGBIRE](https://3dgbire.com/products/einscan-h2-handheld-3d-scanner); [RS UK](https://uk.rs-online.com/web/p/3d-scanners/0334098)
  - Libre (wireless, markerless, full-colour, with onboard NVIDIA compute): $28,999 (MatterHackers), or about $26,000 (All3DP) — [MatterHackers](https://matterhackers.com/store/l/einscan-libre-laser-3d-scanner-wireless-markerless-full-color/sk/M10LPUPH); [All3DP](https://all3dp.com/4/new-wireless-pro-3d-scanner-with-nvidia-computing-onboard-26k/)
- CLO:
  - The Fabric Kit is an ancillary service sold only to companies that have bought CLO for Business. Business and academic licenses are quoted by regional business developers — [CLO community: Fabric Kit](https://support.clo3d.com/hc/en-us/community/posts/360002601048-How-much-is-Fabric-Kit); [CLO support: How much does CLO cost](https://support.clo3d.com/hc/en-us/articles/115012815487-How-much-does-CLO-cost)
  - The student plan is $25/month or $225/year, which CLO describes as 50% off the Individual plan. That implies about $50/month or $450/year for Individual — [CLO support](https://support.clo3d.com/hc/en-us/articles/115012815487-How-much-does-CLO-cost); [G2 (third party, "from $50/month")](https://g2.com/products/clo-3d-fashion/pricing)
- Browzwear (VStitcher/Stylezone):
  - The Freelancer plan is $750/year for a single license (one Stylezone site plus one user); Team and Enterprise plans are by contact only; a free Learner License is for education only — [Browzwear pricing](https://browzwear.com/pricingplans); [Browzwear blog](https://browzwear.com/blog/browzwear-pricing-plan)
  - FAB (Fabric Analyzer by Browzwear) is priced on request according to module requirements — [Techjockey reseller listing](https://techjockey.com/detail/browzwear-fashion-design-software)
- Style3D: no public price list. A third-party review cites $19–$39 (period unclear), with enterprise pricing on quote. Low confidence — [Style3D AI review (third-party)](https://style3daireview.pages.dev/)
- RealityScan (formerly RealityCapture):
  - Free for individuals and companies with under $1M USD revenue over the last 12 months, and for education. Above that threshold it costs $1,250/seat/year, or $1,850/seat/year bundled in the Unreal Subscription — [RealityScan license](https://www.realityscan.com/license); [Radiance Fields](https://radiancefields.com/platforms/realityscan)
  - An Epic update says Unreal Subscriptions no longer include Twinmotion or RealityScan from 27 May 2026 — [Epic/Unreal blog](https://www.unrealengine.com/en-US/blog/we-are-updating-unreal-engine-twinmotion-and-realitycapture-pricing-in-late-april)
- Polycam Business: $400/user/year (about $34/month, annual billing only). A Black-Friday 2026 promotion offered $300/seat — [Polycam Business plan](https://poly.cam/fr-fr/business-plan); [Polycam promo](https://poly.cam/promos/black-friday)

### Inferences
- Lean capture kit for each field team: EinScan H2 (about $5.0k–$5.3k) plus 2× Femto Bolt ($836), for about $6k one-time. Recurring software of about $1.6k/seat/year covers CLO Individual (about $450), Browzwear Freelancer ($750) and Polycam ($400), with RealityScan at $0 below $1M revenue.
- Premium kit: Artec Leo ($34.8k–$38.3k) plus Artec Eva ($19.8k) or EinScan Libre ($26k–$29k), for about $55k–$67k one-time, plus quoted CLO for Business, Fabric Kit and Browzwear team licenses.
- Fabric digitization tools are sold only with business tiers. Owning fabric-physics measurement in-house therefore commits the business to enterprise licensing early. A cheaper early path is to buy fabric physical-property measurement as a service, or to rely on library presets.
- RealityScan's $1M revenue threshold is a real but modest step-up ($1,250/seat/year) once the business scales.

### Gaps
- Not found: photogrammetry multi-camera rigs, motorised turntables (e.g. Ortery, PhotoRobot), mannequins and dress forms (e.g. Alvanon, invisible/ghost forms), studio lighting kits, the Artec Studio software license, and quoted prices for the CLO Fabric Kit and Browzwear FAB.
- Style3D's official pricing and Marvelous Designer's new 2026 indie tier price ([Digital Production](https://digitalproduction.com/2026/01/12/marvelous-designer-adds-indie-pricing-quietly/) reports the tier but the summary gave no figure) are unconfirmed.

---

## 3. Labor cost benchmarks: 3D garment artists, product photography, organizers and stylists (NY, London, Dubai, Madrid), vetted staff

### Takeaway
Marketplace 3D garment artists ask $30–$65/hour, or $50–$100 per simple garment. E-commerce ghost-mannequin imagery costs $25–$120 per image shot and edited, or $0.79–$5 per image for editing alone. Premium NYC organizers bill $225/hour for the lead plus $125/hour per assistant, against a typical NYC market of $55–$130/hour. London organizers bill £40–£50/hour with 3-hour minimums. Luxury stylists in Dubai price in USD ($250/hour). No published organizer hourly rates were found for Dubai or Madrid, and no costs were found for background checks or bonding.

### Cited Findings
- 3D garment artists (marketplace asking prices, not paid rates):
  - Fiverr CLO/Marvelous artists list $30–$65/hour — [Fiverr profile](https://www.fiverr.com/hoodiestudiosfx); [Fiverr profile](https://www.fiverr.com/emmakayk)
  - A freelance CLO 3D designer role (3–5 years' experience) is posted at $40–$60/hour — [Teal job listing](https://www.tealhq.com/job/clo-3d-artist_7ea1a7bf0990ef53a5849a39aa7cf0421d2d6)
  - Per-garment CLO gigs run $50–$100 (2-day delivery) or up to $50 for simple items — [Fiverr gig](https://fiverr.com/eudooria/create-high-quality-3d-clothing-in-clo3d); [Fiverr gig](https://fiverr.com/neus3d/make-3d-garment-and-animation-in-clo-3d)
  - Fiverr's general 3D-artist cost guide gives $45–$1,260 across all 3D work — [Fiverr cost guide](https://fiverr.com/resources/guides/costs/3d-artist)
- Ghost-mannequin and e-commerce photography (vendor guides, 2026; indicative):
  - Outsourced manual ghost-mannequin editing costs $0.79–$5.00 per image: $0.79–$1.50 for a neck joint and $1.50–$3.00 for neck plus sleeve. AI tools start at about $0.19 per image — [FixAnyPhoto guide](https://fixanyphoto.com/guide/the-ghost-mannequin-photo-editing-cost)
  - Full shoot-and-edit runs $25–$120 per image. Another guide gives $5–$25 per image plus a $70–$200 setup fee per session — [FixAnyPhoto guide](https://fixanyphoto.com/guide/the-ghost-mannequin-photo-editing-cost); [WearView FAQ](https://www.wearview.co/faq/how-much-does-ghost-mannequin-photography-cost)
  - Flat-lay setups with props add $30–$75 per image. Squareshot's site now indicates it is closed — [Squareshot](https://www.squareshot.com/ghost-mannequin-photography); [Squareshot closed notice](https://www.squareshot.com/post/per-image-pricing)
  - Editing services advertise rates from $0.25 per image — [Path](https://pathedits.com/pages/ghost-mannequin)
- Professional organizers, New York:
  - New York at Home charges $225/hour for the lead organizer plus $125/hour per assistant, with a 25% weekend premium (undated) — [New York at Home](https://newyorkathome.squarespace.com/about)
  - Thumbtack's average is $65/hour (typical range $60–$75); Taskrabbit's NYC range is $47–$210/hour — [Thumbtack cost guide](https://www.thumbtack.com/p/personal-organizer-cost); [Taskrabbit cost guide](https://www.taskrabbit.com/cost-guides/home-organization)
  - One firm's guide gives a typical $55–$130/hour, with a single closet reset at $360–$720 for 4–8 hours — [Tidy Step by Step](https://tidystepbystep.pages.dev/blog/how-much-does-a-professional-organizer-cost)
  - Average organizer pay in NYC is $50.87/hour (2026). This is a wage, not a client price — [Payscale](https://www.payscale.com/research/US/Job=Professional_Organizer/Hourly_Rate/3c35f146/New-York-NY)
- Professional organizers, London:
  - Wimbledon Decluttering: £40/hour, 3-hour minimum — [Houzz](https://www.houzz.co.uk/professionals/home-storage-designers-and-professional-organisers/wimbledon-decluttering-pfvwgb-pf~725145966)
  - Simplify Stuff: £45/hour plus £10/day travel, 3-hour minimum — [Houzz](https://www.houzz.co.nz/pro/simplifystuff/simplify-stuff)
  - Declutter on Demand: £40–£50/hour in-home, £35/hour on Zoom — [Houzz](https://www.houzz.co.uk/professionals/home-storage-designers-and-professional-organisers/declutter-on-demand-professional-organisers-pfvwgb-pf~1706852681)
  - Airtasker's guide gives £50–£91 (median £70; the unit is unclear) — [Airtasker](https://www.airtasker.com/uk/costs/organising/professional-organiser-cost)
- Dubai: no published AED organizer rate found. A Dubai personal stylist charges US$250 / AED 920 per hour, and a half-day closet analysis costs AED 1,750–3,500 — [Sterling Style Academy](https://sterlingstyleacademy.com/blog/product/dubai-personal-stylist-abu-dhabi-personal-stylist-hourly-rate/); [Sterling Style Academy guide](https://sterlingstyleacademy.com/dubai-personal-stylist-your-complete-guide-to-a-confident-polished-look/)
- Madrid: no published organizer rate found. Personal shoppers charge €15–€47/hour; a wardrobe analysis costs €40–€100 (simple) or €60–€170 (complete) — [Cronoshare](https://www.cronoshare.com/cuanto-cuesta/personal-shopper)
- Wardrobe stylists:
  - NYC: Time Out lists closet "reboots" at $200/hour, styling outings at $125/hour (2-hour minimum) and a $1,350 "Sort, Shop & Style" package (undated) — [Time Out NY](https://www.timeout.com/newyork/shopping/personal-shopper-services-in-nyc)
  - NYC: Thumbtack stylists list $80–$140/hour — [Thumbtack wardrobe consultant cost](https://www.thumbtack.com/p/wardrobe-consultant-cost)
  - An older Style for Hire figure puts stylists at $65–$300/hour — [TechCrunch](https://techcrunch.com/?p=535823)
  - London (checked Oct 2026): men's in-store styling costs £450 for 2 hours or £900 for a 6-hour day; an at-home wardrobe edit costs £650; Sartoria Lab's bundle costs £1,600 against £2,035 à la carte — [The Vou](https://thevou.com/blog/fashion-stylists-costs-and-charges-in-uk/)

### Inferences
- Field-team billing benchmark: one 16-hour (two-day) in-home session by a lead plus an assistant at NYC premium-organizer rates ($350/hour combined) bills about $5,600. The NYC organizer wage of about $51/hour suggests large gross margins on on-site labor if the service is positioned at luxury-organizer price points.
- 2D digitization at commercial shoot-and-edit rates ($25–$120 per image) puts an 800-item wardrobe at about $20k–$96k for one hero image per item. Done in-house, the variable cost is mostly technician time plus $0.79–$5 per image for editing.
- 3D try-on assets are the cost driver. Offshore simple-garment pricing of $50–$100 is a floor; layered or embellished luxury pieces likely cost several times more (hypothesis). An 800-item wardrobe fully in 3D could cost $40k–$400k, so a tiered model (2D for everything, 3D for hero items) is economically necessary.
- London on-site labor benchmarks run about 30–50% below NYC in USD terms. Dubai's luxury service market prices in USD at NYC-like levels. Madrid benchmarks found were stylist and personal-shopper rates only, and are much lower.

### Gaps
- Not found: on-model photography per-look rates; established Western 3D-fashion studio per-asset rate cards; costs of background checks (US FCRA-compliant screening, UK DBS checks), fidelity bonds, and premium household-staffing agency placement fees.
- No Dubai or Madrid professional-organizer hourly rates found.

---

## 4. Compute costs: cloud GPUs, virtual try-on APIs, storage

### Takeaway
Hosted try-on APIs cost about $0.03–$0.38 per image: Kling Image 3.0 at about $0.028, Vertex at about $0.06, Kling VTO at $0.07, FASHN at $0.075–$0.375. Cloud H100s rent for about $1.87–$6.15/GPU-hour and B200s for about $4–$10.58. Per-client compute is therefore trivial; the bigger costs are privacy exposure and vendor churn. Kling's docs scheduled its try-on endpoint for retirement on 15 Sep 2026, and Google's virtual-try-on-001 is reportedly scheduled for deprecation on 15 Mar 2027.

### Cited Findings
- Cloud GPUs (2026, USD per GPU-hour, on-demand unless noted; vendor blogs and indexes with conflicting figures):
  - H100: $1.87–$6.15 (index range, Mar 2026); GMI Cloud $2.00; Lambda about $2.49 (PCIe) — [AIMultiple GPU index](https://aimultiple.com/gpu-index); [Spheron H100 2026](https://www.spheron.network/blog/h100-price-per-hour-2026/); [Lambda pricing](https://lambda.ai/pricing)
  - H100 on hyperscalers: AWS P5 Capacity Blocks $5.191; Azure figures conflict ($6.98 vs $12.29) — [CloudZero](https://www.cloudzero.com/blog/cloud-gpu-pricing/); [Cast AI](https://cast.ai/blog/gpu-cloud-pricing/)
  - B200: $5.98–$8.60 across providers; GMI $4.00; Nebius $5.50; AWS P6e capacity block $10.582 — [Spheron 2026 comparison](https://spheron.network/blog/gpu-cloud-pricing-comparison-2026/); [Spheron B200](https://www.spheron.network/blog/nvidia-b200-cloud-pricing-2026/)
  - AWS reportedly raised H200 instance prices 15% on 4 Jan 2026 — [CloudZero](https://www.cloudzero.com/blog/cloud-gpu-pricing-comparison)
- FASHN:
  - $0.075 per image on demand via prepaid credits. Billing is per successful output, and failed predictions use no credits — [FASHN API pricing](https://help.fashn.ai/plans-and-pricing/api-pricing); [FASHN docs](https://docs.fashn.ai/llms-full.txt)
  - fal.ai lists FASHN v1.6 at $0.075 per generation — [fal.ai](https://fal.ai/models/fal-ai/fashn/tryon/v1.6/llms.txt)
  - A competitor's blog claims "Try-On Max" costs 2 credits (about $0.15) at 1K and 5 credits (about $0.375) in 4K mode. Unverified — [Fitroom blog](https://fitroom.app/blog/?p=1222)
- Google Vertex AI Virtual Try-On (virtual-try-on-001):
  - About $0.06 per image according to third-party trackers, not verified against Google's price page (the fetch was truncated). It returns up to four outputs per prompt — [Bifrost/Maxim model library](https://www.getmaxim.ai/bifrost/model-library/compare/vertex_ai/virtual-try-on-001); [PicassoIA blog](https://blog.picassoia.com/virtual-try-on-api-pricing-clothes-glasses-and-gemini); [Google Cloud model doc](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/imagen/virtual-try-on-001)
  - Deprecation is reportedly scheduled for 15 Mar 2027 — [Bifrost/Maxim](https://www.getmaxim.ai/bifrost/model-library/compare/vertex_ai/virtual-try-on-001)
- Kling (Kolors) Virtual Try-On:
  - 1 unit per call at $0.07/unit. The capability was to be retired on 15 Sep 2026, with Kling Image 3.0 / 3.0 Omni suggested instead (8 units = $0.028 per 1K–2K image) — [Kling API pricing](https://kling.ai/document-api/pricing/base/image.md); [Kling VTO doc](https://kling.ai/document-api/api/image/virtual-try-on.md)
  - A trial package of 100 units costs $4.90 and a 15,000-unit package $1,050 — [PricingSaaS](https://pricingsaas.com/companies/klingai)
  - Resellers: fal $0.07 and CometAPI $0.066 — [fal.ai](https://fal.ai/models/fal-ai/kling/v1-5/kolors-virtual-try-on/llms.txt); [CometAPI](https://www.cometapi.com/models/kling/kling-virtual-try-on/)

### Inferences
- Per-client API cost is small. At 15 renders/day (about 5,500/year), a client costs about $150–$820/year at $0.028–$0.15 per image, or about $2,000/year at 4K ($0.375). It is not a pricing constraint.
- The real cost of third-party APIs is legal (see Sections 6–7). Sending a client's body or face imagery to a hosted model is a disclosure to a third party under BIPA §15(d) and a processor/transfer issue under GDPR. Kling is a Chinese provider, which raises cross-border transfer and government-access concerns. On-premise inference avoids both.
- Edge-versus-cloud breakeven: an RTX 5090 at about $3,700 equals roughly 600–1,850 H100-hours at $2–$6/hour. Owned edge GPUs pay back quickly for always-on mirrors. Cloud GPUs suit bursty offline garment processing; assuming 0.5–2 GPU-hours per garment (hypothesis), that is about $1–$12 per garment.
- Vendor churn is high: Kling's docs scheduled VTO retirement for Sept 2026 and Google VTO deprecation is reportedly set for 2027. Budget for a model-agnostic pipeline, or self-hosted models, rather than depending on one API.

### Gaps
- No per-second pricing found for video try-on (FASHN video, Kling video, Veo).
- Storage list prices (AWS S3 Standard, Glacier tiers) could not be verified; the aws.amazon.com fetch was blocked. Directionally, a 1,000-item wardrobe of 3D assets (meshes plus PBR textures) is likely well under 1 TB, so storage is probably immaterial next to labor. Verify both the asset sizes and the prices.
- Google's official Imagen/VTO price line is unverified; the page fetch was truncated.

---

## 5. Comparable pricing models: retainers, per-item fees, memberships, hardware sale vs lease, CEDIA integrator norms

### Takeaway
The best verified anchors come from the custom-integration (CEDIA/CE Pro) world:
- about $107/hour average for installation and $114/hour for service (2023 national averages);
- service plans at about 5–8% of installed price per year;
- monthly service plans (a historical $150/month example).

Luxury styling packages give consumer-side anchors ($1,350 NYC package; £1,600 London bundle; AED 1,750–3,500 for a Dubai half-day). I found no published price lists for luxury wardrobe digitization or membership services.

### Cited Findings
- CE Pro's 2023 study gives national average hourly rates charged to clients of $106.67 for installation and $114.28 for service — [CE Pro](https://www.cepro.com/business-support/research/ce-pro-integrator-wage-salary-pay-study-findings/)
- CE Pro's 2017 study gave a Pacific Coast installation average of $103.56/hour — [CE Pro 2017 study](https://www.cepro.com/download/research-2017-ce-pro-labor-rates-study/)
- IPVM (2013): 90% of security integrators charged $75–$125/hour — [IPVM](https://ipvm.com/reports/security-integrator-hourly-rates)
- Industry commentary puts typical service contracts at about 5–8% of the installed contract price. One small integrator's plan included 20 labor hours for $150/month (2016 example). Service plans are framed around keeping systems working, not just break/fix — [CE Pro $150/month plan](https://www.cepro.com/news/ihiji_integrator_profitable_150_month_service_plan); [Residential Systems](https://www.residentialsystems.com/features/maintaining-customer-joy-feature); [D-Tools](https://www.d-tools.com/resource-center/sales_management/recurring-revenue)
- CEDIA promotes recurring-revenue models to its members (post dated 18 Aug 2025, updated 20 Mar 2026) — [CEDIA](https://cedia.org/smart-home-professionals/news/generating-recurring-revenue-in-the-smart-home-industry/)
- Hardware financing precedent: Samsung finances the 98" QM98C at $199.99/month over 24 months — [Samsung US](https://www.samsung.com/us/business/displays/4k-uhd/qm-series/qmc-series-98-lh98qmcebgcxza)
- Luxury styling package anchors: NYC $1,350 in-home closet edit, shopping and styling package — [Time Out NY](https://www.timeout.com/newyork/shopping/personal-shopper-services-in-nyc); London Sartoria Lab £1,600 bundle (£2,035 à la carte) — [The Vou](https://thevou.com/blog/fashion-stylists-costs-and-charges-in-uk/); Dubai half-day closet analysis AED 1,750–3,500 — [Sterling Style Academy](https://sterlingstyleacademy.com/dubai-personal-stylist-your-complete-guide-to-a-confident-polished-look/)
- Premium 3D devices are sold on quote with corporate volume discounts (Proto) — [Proto Epic sales sheet](https://protohologram.com/wp-content/uploads/2022/11/Proto_Epic_Sales_Sheet.pdf); [Entrepreneur](https://entrepreneur.com/business-news/proto-hologram-boxes-project-3d-images-like-the-jetsons/480494)

### Inferences
- A pricing architecture consistent with these anchors (all figures are hypotheses to test, not benchmarks):
  - **Onboarding and digitization fee, tiered per item.** 2D catalog item: $40–$150, against $25–$120 per image commercial shoot-and-edit plus a luxury handling premium. 3D try-on-ready item: $250–$750, against $50–$100 offshore simple-garment labor, a 2–5× complexity factor and in-home logistics.
  - **Hardware.** Sell with a cost-plus margin or lease over 24–36 months; Samsung's 24-month financing shows the market accepts financed displays. Include a pass-through clause for memory-driven GPU price swings (Section 1).
  - **Installation.** Bill hourly at premium-metro integrator rates, above the $107–$114 national average, or as a fixed fee per tier.
  - **Annual membership or retainer.** Bundle software, new-purchase ingestion, seasonal re-scans and support. The integrator norm of 5–8% of installed price per year is a floor; the luxury positioning (styling sessions, concierge) supports far more.
- Illustrative wardrobe: 800 items (all 2D, 100 hero items in 3D), billed at $60 per 2D item and $400 per 3D item, comes to about $48k + $40k = $88k in digitization fees, plus $15k–$90k in hardware and a recurring membership. This should be tested against the demand research done by other researchers.

### Gaps
- No published pricing found for existing luxury wardrobe-inventory or closet-management services, concierge retainers or family-office vendor fees.
- No CEDIA-published benchmarks found for design fees (percentage of project) or equipment margins. 2025–2026 CE Pro labor-rate figures were not found; the newest is the 2023 study.

---

## 6. Privacy and biometrics law: is a body scan, body-shape model or face geometry "biometric data"? Consents, retention, deletion

### Takeaway
It depends on the regime:
- **BIPA (Illinois) and CUBI (Texas)** cover only enumerated identifiers (face and hand geometry, iris, fingerprint, voice), so a body-shape model is not itself covered. The mirror camera's face-geometry processing is the main trigger. BIPA requires a written release before capture and destruction within 3 years at most; its private right of action now pays per person, not per scan, after the 7th Circuit's April-2026 ruling that the 2024 amendment is retroactive.
- **GDPR and UK GDPR** treat body or face data as special-category biometric data only when processed to uniquely identify someone. Body models may still be health data.
- **The EU AI Act** defines "biometric data" more broadly but expressly treats virtual try-on preview features as "ancillary", not biometric categorisation.
- **UAE and Saudi PDPLs** list biometric data as sensitive. The UAE's executive regulations are still pending as of mid-2026.

### Cited Findings
**Illinois BIPA (740 ILCS 14)**
- Definitions: a "biometric identifier" is a retina or iris scan, fingerprint, voiceprint, or scan of hand or face geometry. Photographs and physical descriptions (height, weight, hair or eye colour) are excluded, as is information captured in a health-care setting — [740 ILCS 14/10 †](https://www.ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004&ChapterID=57)
- Duties under §15:
  - a public written policy with a retention schedule; destruction when the initial purpose is satisfied or within 3 years of the last interaction, whichever comes first;
  - written notice of purpose and term, and a written release, before collection;
  - no selling or profiting; no disclosure without consent;
  - a reasonable standard of care — [740 ILCS 14/15 †](https://www.ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004&ChapterID=57)
- Remedies under §20: $1,000 liquidated damages for negligent violations or $5,000 for intentional or reckless ones (or actual damages if higher), plus attorneys' fees — [740 ILCS 14/20 †](https://www.ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004&ChapterID=57)
- The 2024 amendment (Public Act 103-0769, effective 2 Aug 2024) limits repeated collection of the same identifier from the same person by the same method to a single recovery — [Sidley](https://datamatters.sidley.com/2026/04/08/seventh-circuit-limits-potential-damages-under-bipa-holds-2024-amendment-applies-retroactively/); [Shook Hardy & Bacon](https://www.shb.com/intelligence/client-alerts/bipa/2026-hutchinson-wolfe-seventh-circuit-clay). (My understanding is that the amendment also lets an electronic signature satisfy the "written release" requirement; verify against the Act text.)
- *Clay v. Union Pacific R.R.* (7th Cir., 1 Apr 2026) held the amendment retroactive to pending cases because it is remedial (it governs damages, not liability). Recovery is per person rather than per scan; in *Clay* itself, about 1,500 alleged scans would have meant about $7.5M on a per-scan theory. The court distinguished *Cothron* as an accrual decision. This is a federal prediction of Illinois law; Illinois state courts are not bound — [Sidley](https://datamatters.sidley.com/2026/04/08/seventh-circuit-limits-potential-damages-under-bipa-holds-2024-amendment-applies-retroactively/); [Duane Morris](https://blogs.duanemorris.com/classactiondefense/2026/04/03/seventh-circuit-holds-bipa-amendment-applies-retroactively-reversing-three-illinois-federal-court-decisions/); [WilmerHale](https://www.wilmerhale.com/en/insights/blogs/wilmerhale-privacy-and-cybersecurity-law/20260514-seventh-circuit-weighs-in-on-critical-bipa-retroactivity-question); [Reed Smith](https://www.reedsmith.com/our-insights/blogs/viewpoints/102moxx/the-clay-decision-how-the-7th-circuit-is-molding-the-future-of-bipa-damages); [Baker McKenzie](https://www.bakermckenzie.com/en/insight/publications/2026/05/united-states-when-the-ground-suddenly-shifts)

**Texas**
- CUBI (Tex. Bus. & Com. Code §503.001):
  - A biometric identifier is a retina or iris scan, fingerprint, voiceprint, or record of hand or face geometry.
  - Before capturing one for a commercial purpose, the business must inform the person and obtain consent.
  - Sale and disclosure are restricted, and reasonable care is required.
  - The identifier must be destroyed within a reasonable time, and no later than the first anniversary of the date the purpose expires.
  - Enforcement is by the Attorney General only, with civil penalties of up to $25,000 per violation — [Tex. Bus. & Com. Code §503.001 †](https://statutes.capitol.texas.gov/Docs/BC/htm/BC.503.htm); [Texas AG CUBI page](https://www.texasattorneygeneral.gov/consumer-protection/file-consumer-complaint/consumer-privacy-rights/biometric-identifier-act)
- The Texas Data Privacy and Security Act (ch. 541) separately treats biometric data processed to uniquely identify a person as sensitive data that requires consent — [Tex. Bus. & Com. Code ch. 541 †](https://statutes.capitol.texas.gov/Docs/BC/htm/BC.541.htm)

**Washington**
- My Health My Data Act (RCW 19.373): "consumer health data" includes biometric data, meaning data generated from measurement or technological processing of physiological, biological or behavioural characteristics that identifies a consumer. That includes face imagery from which an identifier template can be extracted. The Act requires consent to collect and separate consent to share, and creates a private right of action through the Consumer Protection Act — [RCW 19.373 †](https://app.leg.wa.gov/RCW/default.aspx?cite=19.373)
- The first class action, *Maxwell v. Amazon.com*, was filed on 10 Feb 2025 and alleges collection of biometric and precise location data; its 2026 status is unconfirmed — [WilmerHale](https://www.wilmerhale.com/en/insights/blogs/wilmerhale-privacy-and-cybersecurity-law/20250220-first-lawsuit-filed-under-washingtons-my-health-my-data-act); [Paul Hastings](https://www.paulhastings.com/thought-leadership/biometrics-litigation-update-first-class-action-complaint-filed-under-washingtons-my-health-my-data-act-is-your-company-ready); [Perkins Coie](https://perkinscoie.com/insights/blog/my-health-my-data-act-part-1-washington-state-joins-biometric-litigation-fray)
- Washington also has a separate commercial biometric-identifier statute, RCW 19.375 — [RCW 19.375 †](https://app.leg.wa.gov/RCW/default.aspx?cite=19.375)

**California (CCPA/CPRA)**
- "Biometric information" means characteristics used, or intended to be used, to establish identity, including face imagery from which a faceprint can be extracted (§1798.140(c)) — [Cal. Civ. Code §1798.140 †](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.140)
- "Sensitive personal information" includes processing biometric information to uniquely identify a consumer and personal information concerning health (§1798.140(ae)) — [Cal. Civ. Code §1798.140 †](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.140)
- Consumers have a right to limit the use of sensitive personal information — [§1798.121 †](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.121)
- The CCPA applies above $25M annual revenue (CPI-adjusted), at 100,000+ consumers or households, or where 50%+ of revenue comes from selling or sharing data (§1798.140(d)) — [§1798.140 †](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.140)

**Colorado**
- HB24-1130 amended the Colorado Privacy Act, effective 1 Jul 2025, with these features:
  - It applies to any controller processing biometric data of Colorado residents, even below the CPA's usual thresholds.
  - Written notice is required before collection.
  - A public written policy with retention and destruction deadlines is required.
  - Sale or trade of biometric identifiers is banned, and disclosure generally needs consent.
  - Employees are partly carved out of "consumer".
  — [Signed bill](https://leg.colorado.gov/sites/default/files/2024a_1130_signed.pdf); [Venable](https://www.venable.com/insights/publications/2024/06/colorado-amends-state-privacy-law-to-include); [Hunton](https://www.hunton.com/privacy-and-information-security-law/new-colorado-law-imposes-heightened-requirements-for-the-collection-and-processing-of-biometric-data); [Littler](https://www.littler.com/publication-press/publication/implications-employers-colorados-new-biometrics-law)

**EU GDPR**
- Biometric data is personal data from specific technical processing of physical, physiological or behavioural characteristics that "allow or confirm the unique identification" of a person (Art. 4(14)).
- Art. 9(1) prohibits processing biometric data "for the purpose of uniquely identifying a natural person" and data concerning health (Art. 4(15)), unless an exception applies such as explicit consent (Art. 9(2)(a)).
- Recital 51: photographs are not systematically special-category data, only when processed through specific technical means for unique identification or authentication.
- Other relevant rules: storage limitation (Art. 5(1)(e)), erasure (Art. 17), DPIAs (Art. 35), security (Art. 32), 72-hour breach notice (Art. 33), and fines of up to €20M or 4% of global turnover (Art. 83(5)) — [GDPR, Reg. (EU) 2016/679 †](https://eur-lex.europa.eu/eli/reg/2016/679/oj)

**EU AI Act (Reg. (EU) 2024/1689)**
- Art. 3(34) defines "biometric data" as personal data from specific technical processing of physical, physiological or behavioural characteristics. Unlike the GDPR, it has no identification element.
- Art. 3(40) defines a "biometric categorisation system" but excludes features that are ancillary to another commercial service and strictly necessary for objective technical reasons. Recital 16 gives, as an example of an ancillary feature, filters on online marketplaces that categorise facial or body features so a consumer can preview a product on themselves.
- Art. 5(1)(g) prohibits biometric categorisation that infers race, political opinions, trade-union membership, religion, sex life or sexual orientation. Art. 5(1)(f) prohibits emotion recognition in workplaces and education.
- Art. 50(2) requires providers of systems that generate synthetic images or video to mark outputs as AI-generated in a machine-readable way. Art. 50(4) requires deployers to disclose deepfakes.
- Art. 2(10) exempts natural-person deployers using a system for purely personal, non-professional activity.
- Penalties: up to €35M or 7% for prohibited practices and up to €15M or 3% for other obligations (Art. 99), with the lower of the two caps for SMEs — [AI Act †](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)
- Digital Omnibus on AI:
  - Moves Annex III high-risk obligations to 2 Dec 2027 and Annex I obligations to 2 Aug 2028.
  - Moves certain machine-readable marking/watermarking obligations to 2 Dec 2026.
  - The Council gave final approval on 29 Jun 2026 and the regulation entered into force around 27 Jul 2026; sources differ on the formal adoption date — [Gibson Dunn](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement); [Orrick](https://www.orrick.com/ja-JP/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes); [Pinsent Masons](https://www.pinsentmasons.com/Out-Law/News/Rules-high-risk-AI-delayed-under-EU-omnibus-deal); [Loyens & Loeff](https://www.loyensloeff.com/fr/insights/news--events/news/eu-ai-act-key-amendments-adopted-under-digital-omnibus-package/); [Cuatrecasas](https://www.cuatrecasas.com/en/portugal/intellectual-property/art/council-eu-approves-digital-omnibus-ai)

**UK**
- UK GDPR has the same Art. 4(14) / Art. 9 structure — [UK GDPR †](https://www.legislation.gov.uk/eur/2016/679/contents)
- The ICO's biometric recognition guidance (Feb 2024) separates "biometric data" from "special category biometric data", the latter being data used to uniquely identify someone — [ICO biometric guidance †](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/biometric-data-guidance-biometric-recognition/)

**Spain (AEPD)**
- The AEPD treats facial recognition as special-category processing. In private security, it says such use needs an essential public interest and a justification for why less intrusive measures are not enough — [AEPD press note](https://aepd.es/es/prensa-y-comunicacion/notas-de-prensa/AEPD-informe-sistemas-reconocimiento-facial-empresas-seguridad-privada)
- It distinguishes identification from verification/authentication when deciding special-category status — [AEPD report 0047/2021](https://www.aepd.es//documento/2021-0047.pdf)
- Its 2023 guide on biometric attendance control classed biometrics for both identification and authentication as high risk — [AEPD](https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/la-aepd-publica-una-guia-sobre-la-utilizacion-de-datos)
- In June 2025 it sanctioned AI biometric processing in online university exams — [AEPD](https://www.aepd.es/informes-y-resoluciones/criterios-juridicos-aepd/aepd-sanciona-tratamiento-datos-biometricos-ia)
- Spain's National High Court (Audiencia Nacional) reportedly annulled the 2023 guide in 2026 without changing the substantive special-category approach. This is from a secondary report only — [Cuatrecasas](https://www.cuatrecasas.com/es/spain/propiedad-intelectual/art/an-anula-guia-biometricos-ahora-que)

**UAE**
- Federal Decree-Law 45/2021 (the PDPL) lists biometric data as sensitive personal data — [PwC UAE handbook](https://www.pwc.com/m1/en/services/consulting/technology/cyber-security/documents/uae-data-privacy-responsible-ai-handbook.pdf)
- Its executive regulations had still not been issued as of May/June 2026. A new federal authority for AI and data (June 2026) is expected to finalise them, and Chambers calls the PDPL "very much a work in progress" — [Morgan Lewis](https://www.morganlewis.com/pubs/2026/06/uae-establishes-federal-authority-for-artificial-intelligence-and-data); [Chambers 2026](https://chambers.com/practice-guides/guides/data-protection-privacy-2026/uae/law-and-practice)

**Saudi Arabia**
- The PDPL treats biometric data as sensitive data. Legitimate interest cannot be the lawful basis for sensitive data, and sensitive data cannot be used for marketing (per PwC; other firms describe the lawful-basis rule differently) — [PwC KSA handbook](https://www.pwc.com/m1/en/services/consulting/technology/cyber-security/documents/ksa-data-privacy-and-responsible-ai-handbook-ws.pdf); [Chambers 2026](https://chambers.com/practice-guides/guides/data-protection-privacy-2026/saudi-arabia/law-and-practice)
- Unlawfully disclosing sensitive data with intent to harm can draw fines of up to SAR 3M, per one source — [Chambers 2026](https://chambers.com/practice-guides/guides/data-protection-privacy-2026/saudi-arabia/law-and-practice)
- SDAIA's consultation (6 Oct to 5 Nov 2026) proposes registration for controllers that process sensitive data and explicit DPIAs. These are proposals only — [Akin Gump](https://www.akingump.com/print/v2/content/1137625/saudi-data-and-ai-authority-proposes-amendments-to-implementing-regulations-of-the-pdpl-10-key-proposed-changes.pdf)

### Inferences
- **Classification matrix (my synthesis; verify with counsel):**

| Data element | BIPA / CUBI | CCPA | WA MHMDA | GDPR / UK GDPR | EU AI Act |
|---|---|---|---|---|---|
| Garment-only scans (no person) | Not biometric | Personal information if linked to the household | Not health data | Personal data if linked to the client (it reveals lifestyle and wealth) | Not biometric |
| Body-shape / measurement model | Not an enumerated identifier unless face or hand geometry is included | Biometric information only if used or intended to identify; may be health-related sensitive data | Biometric only if it identifies; measurements tied to health could be health data | Biometric only if it allows unique ID; Art. 9 only if processed to ID; may be health data (pregnancy, disability, weight) | "Biometric data" under the broad Art. 3(34); try-on preview is ancillary per Recital 16 |
| Face mesh / face tracking by the mirror camera | Likely a "scan/record of face geometry"; courts split on whether identifiability is required (Section 7) | Biometric information if a faceprint is extractable | Face imagery from which a template can be extracted | Special category if used to recognise or log in the user | Biometric data; face recognition for login = biometric verification |
| Photos / video of the client | Photographs are excluded unless geometry is extracted | Personal information | Possibly biometric (imagery) | Personal data; per Recital 51, not automatically special category | Biometric data if technically processed |
| Home-interior imagery | n/a | Personal information (household) | n/a | Personal data | n/a |

- **Who must consent.** Each person whose face geometry is captured must give consent: under BIPA a written release, and under CUBI notice plus consent before capture. That includes household members, children, domestic staff and guests who walk past an always-on mirror. Practical design responses: capture only after the enrolled user starts a session through a non-biometric method (app or NFC token); detect and blur or discard non-enrolled people on the device; fit a physical camera shutter; exclude children by default.
- **Retention policy.** One policy can satisfy every regime reviewed:
  - delete raw scan imagery immediately after the body model is built;
  - keep the body model only while the membership is active;
  - delete everything automatically 12 months after the last interaction, which meets CUBI's one-year-after-purpose limit and is well inside BIPA's 3-year cap;
  - complete verified deletion requests within 30 days;
  - publish a written retention schedule (required by BIPA §15(a) and Colorado).
- **Post-amendment BIPA exposure.** Exposure is now per person. For example, 150 Illinois client households × 4 people captured × $5,000 (reckless) = $3M plus plaintiffs' fees (illustrative). This is a small class but a high-profile one, and plaintiffs' firms target "virtual try-on" (Section 7).
- **Geography matters.** Several UHNW enclaves sit in biometric-regulated states: Chicago's North Shore (BIPA), Dallas/Houston (CUBI, TDPSA), Medina/Bellevue WA (MHMDA, no revenue threshold), Aspen/Vail (Colorado, applies regardless of CPA thresholds) and LA/SF (CCPA, though a small startup may fall below its thresholds).
- **EU/UK.** A try-on body model used only to drape garments is arguably not Art. 9 biometric data, but it should be treated as special category anyway (possible health data, intimate imagery). Rely on explicit consent and run a DPIA before launch in Madrid or London.
- **AI Act implications.** Under Recital 16, a try-on preview is not a regulated "biometric categorisation system". Two exceptions: inferring protected attributes (for example skin tone used as a proxy for ethnicity in styling recommendations) risks the Art. 5(1)(g) ban, and inferring mood for outfit suggestions would be emotion recognition, which is Annex III high-risk and carries Art. 50(3) transparency duties. Synthetic try-on renders likely attract the Art. 50(2) machine-readable marking duty for the provider.
- **Gulf.** Biometric data is "sensitive" in both the UAE and Saudi Arabia, and both regimes are in flux (UAE regulations pending; Saudi amendments under consultation). Processing data locally, on the device in the client's home, reduces both compliance burden and cross-border transfer risk.

### Gaps
- Not verified in session: the FTC's 2023 policy statement on biometric information and the FTC's Rite Aid order; the NYC biometric identifier law (applies to commercial establishments, relevant only to a showroom); other US state comprehensive laws that treat biometrics as sensitive; CPPA regulations effective 2026 on risk assessments and automated decision-making; UK Data (Use and Access) Act 2025 changes; the DIFC (DIFC DP Law No. 5 of 2020) and ADGM free-zone regimes; Saudi and UAE cross-border transfer rules.
- Colorado's exact destruction deadlines: search summaries of the bill text mention "one year after the consumer's last interaction" and "30 days after a verified deletion request" in a draft. I could not confirm the enacted figure (commonly reported as 24 months); check C.R.S. 6-1-1314.
- The CCPA's 2025–2026 CPI-adjusted revenue threshold was not verified.

---

## 7. Enforcement and class actions involving virtual try-on (BIPA and related)

### Takeaway
Virtual try-on is an established BIPA plaintiffs' niche. Results are mixed at the pleading stage:
- *Castelaz v. Estée Lauder* was dismissed in January 2024 for failure to allege identifiability.
- Dior was dismissed.
- Claims against Estée Lauder (*Kukovec*), Louis Vuitton and M.A.C. (June 2026) survived motions to dismiss.

The 7th Circuit has been plaintiff-friendly: it affirmed class certification against Amazon's try-on tool (Dec 2025) and revived the Gunnar Optiks eyewear case (Jul 2026). Resolved cases have mostly settled; Charlotte Tilbury paid about $2.93M.

### Cited Findings
- **Charlotte Tilbury.** About $2.925M BIPA settlement over facial geometry collected by its try-on tool, with no admission of wrongdoing. The claim deadline was 2 Jan 2025 — [ClassAction.org](https://www.classaction.org/news/charlotte-tilbury-settles-bipa-class-action-for-2.92-million); [Top Class Actions](https://topclassactions.com/lawsuit-settlements/closed-settlements/2-925m-charlotte-tilbury-bipa-settlement); [ID Tech Wire](https://idtechwire.com/charlotte-tilbury-beauty-agrees-to-2-9m-settlement-over-biometric-data-collection)
- **Amazon.** In December 2025 the 7th Circuit affirmed certification of a class of Amazon virtual try-on users, and Amazon "fails to shed class status" — [Bloomberg Law](https://news.bloomberglaw.com/litigation/amazon-fails-to-shed-class-status-in-virtual-try-on-privacy-suit); [Law360/Mealey's](https://www.law360.com/mealeys/articles/2425556)
- **Gunnar Optiks (eyewear).** In July 2026 the 7th Circuit revived a proposed class action over the company's online try-on tool, holding that the district court erred in dismissing it. The detailed holding could not be fetched — [Law360](https://www.law360.com/articles/2499706); [DiCello Levitt](https://dicellolevitt.com/seventh-circuit-revives-illinois-biometric-privacy-class-action-against-gunnar-optiks/)
- **M.A.C. Cosmetics.** In *Javid v. M.A.C. Cosmetics* (Cook County No. 2025-CH-08774), the court denied MAC's motion to dismiss in June 2026. No class has been certified and there is no settlement; the claims are allegations only — [OpenClassActions](https://openclassactions.com/lawsuits/mac-cosmetics-virtual-try-on-bipa-class-action-lawsuit.php); [BeautyMatter](https://beautymatter.com/articles/mac-cosmetics-biometric-blind-spot)
- **Estée Lauder.**
  - In *Kukovec* (N.D. Ill., Nov 2022), the court largely denied the motion to dismiss and found a negligent BIPA violation plausibly alleged — [Duane Morris](https://blogs.duanemorris.com/classactiondefense/2022/11/11/illinois-federal-court-rejects-efforts-to-dismiss-bipa-claims-involving-virtual-try-on-technology/)
  - *Castelaz v. Estée Lauder* (N.D. Ill. No. 1:22-cv-05713) was dismissed on 10 Jan 2024 (Judge Jenkins) because plaintiffs did not allege the scans could identify a person. Technology vendor Perfect Corp. was dismissed for lack of personal jurisdiction. The court relied on a December-2023 decision dismissing an Aveda hair-colour try-on suit. Law360 headlined the win "For Now" — [The Fashion Law](https://www.thefashionlaw.com/estee-lauder-beats-bipa-lawsuit-over-virtual-try-on-tools/); [IAPP](https://iapp.org/news/b/us-court-dismisses-estee-lauder-biometric-privacy-lawsuit); [Paul Hastings](https://www.paulhastings.com/insights/ph-privacy/not-enough-in-estee-lauder-bipa-suit-chicago-federal-judge-rules-make-up-try); [Law360](https://law360.com/articles/1784810)
- **Dior.** Dismissed from an Illinois BIPA class action challenging its try-on technology — [Duane Morris](https://blogs.duanemorris.com/classactiondefense/author/kabonner)
- **Louis Vuitton.** A New York federal court denied in part LV's motion to dismiss BIPA claims over its try-on tool — [Duane Morris](https://blogs.duanemorris.com/classactiondefense/?p=180)
- **Other filings.** Complaints have been filed against AS Beauty (CoverFX.com facial scans) and Wella — [ClassAction.org (AS Beauty)](https://www.classaction.org/news/as-beauty-group-hit-with-biometric-privacy-lawsuit-in-illinois-over-coverfx.com-facial-scans); [ClassAction.org (Wella)](https://www.classaction.org/news/wella-facing-biometric-privacy-lawsuit-in-illinois-over-facial-scans)
- **Texas regulators.**
  - The Meta $1.4B CUBI settlement was finalised on 30 Jul 2024, the largest from a single state — [Texas AG](https://www.texasattorneygeneral.gov/news/releases/attorney-general-ken-paxton-secures-14-billion-settlement-meta-over-its-unauthorized-capture)
  - Google agreed to a $1.375B privacy settlement on 31 Oct 2025; whether it involved CUBI is unconfirmed — [Bracewell](https://www.bracewell.com/resources/google-agrees-to-1-375-billion-settlement-as-texas-attorney-general-continues-data-privacy-push/)
  - In May 2026 the Texas AG opened an investigation into Meta's smart glasses and possible mass facial-geometry collection — [National Law Review](https://natlawreview.com/article/texas-ag-opens-investigation-meta-glasses-reviving-biometric-privacy-pressure-meta)

### Inferences
- The defense that worked in *Castelaz* (no allegation that the scans identify anyone) is weakening in the 7th Circuit, given the Amazon class certification and the Gunnar revival. A home mirror that recognises the enrolled user is, by design, identifying, so the business could not rely on that defense at all.
- Technology vendors get sued alongside brands; Perfect Corp. was named in *Castelaz*. A white-label mirror provider partnering with luxury brands or retailers would be a co-defendant. Brand partnership contracts need BIPA/CUBI indemnities, consent-flow ownership and data-flow mapping.
- *Clay* makes exposure per person, so damages no longer scale with every mirror session. Claims are still certifiable and fee-shifting, and the reputational harm to a discreet luxury brand would exceed the statutory damages.

### Gaps
- No BIPA try-on suits against Ulta or Warby Parker were found (the search budget ran out). The eyewear "health care exemption" line of cases (for example against VSP and Frames for America) was not verified this session.
- The detailed holdings in the Amazon (Dec 2025) and Gunnar Optiks (Jul 2026) decisions, the exact case captions, and whether *Castelaz* was appealed or refiled are not confirmed; the source hosts were blocked.

---

## 8. Security and trust: threat model, architecture, standards, cyber/professional/bailee insurance, staff vetting, UHNW norms

### Takeaway
The dominant risk is a breach or insider leak of intimate body imagery and home-interior imagery of wealthy people, enabling extortion, deepfakes or physical targeting. The defensible design is edge-only processing:
- raw imagery never leaves the house;
- client-held encryption keys;
- zero-retention contracts for any cloud step;
- SOC 2 / ISO 27001 assurance;
- vetted, bonded, NDA-bound field teams.

Product-security laws for connected devices (the EU Cyber Resilience Act, EU radio-equipment cybersecurity rules, UK PSTI, California's IoT law) also apply to a camera-equipped mirror. I could not source 2026 cost benchmarks for SOC 2, ISO 27001, cyber insurance or bonding.

### Cited Findings
- **Statutory security duties.**
  - BIPA §15(e) requires storing, transmitting and protecting biometric data with a reasonable standard of care at least as protective as for other confidential information — [740 ILCS 14/15 †](https://www.ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004&ChapterID=57)
  - CUBI requires reasonable care — [Tex. Bus. & Com. Code §503.001 †](https://statutes.capitol.texas.gov/Docs/BC/htm/BC.503.htm)
  - GDPR Art. 32 requires appropriate security, and Arts. 33–34 require breach notice to the regulator within 72 hours and to affected people where the risk is high — [GDPR †](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- **California breach right of action (CCPA §1798.150).** Statutory damages are $100–$750 per consumer per incident, or actual damages, for breaches of non-encrypted, non-redacted personal information as defined in §1798.81.5. That definition covers unique biometric data used to authenticate a person, but excludes photographs unless they are used or stored for facial recognition — [§1798.150 †](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.150); [§1798.81.5 †](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.81.5)
- **Connected-device security laws.**
  - California requires "reasonable security features" on connected devices, such as unique preprogrammed passwords (§1798.91.04) — [§1798.91.04 †](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.91.04)
  - The EU Cyber Resilience Act (Reg. 2024/2847) covers products with digital elements; reporting obligations apply from 11 Sep 2026 and most obligations from 11 Dec 2027 — [CRA †](https://eur-lex.europa.eu/eli/reg/2024/2847/oj)
  - The EU Radio Equipment Directive delegated act on cybersecurity (Reg. 2022/30) has applied since 1 Aug 2025 — [Delegated Reg. 2022/30 †](https://eur-lex.europa.eu/eli/reg_del/2022/30/oj)
  - The EU Data Act (Reg. 2023/2854) has applied since 12 Sep 2025, with design-for-data-access duties for connected products placed on the market from 12 Sep 2026 — [Data Act †](https://eur-lex.europa.eu/eli/reg/2023/2854/oj)
  - The UK PSTI Act 2022 connectable-product security regime has been in force since 29 Apr 2024 — [PSTI Act 2022 †](https://www.legislation.gov.uk/ukpga/2022/46/contents)
- **Staff vetting.** US background checks of field staff through a consumer reporting agency require a stand-alone disclosure and written authorisation (FCRA §604(b)(2)) — [15 U.S.C. §1681b †](https://www.law.cornell.edu/uscode/text/15/1681b)
- **Regulator attention to ambient cameras.** The Texas AG's 2026 Meta-glasses investigation targets possible mass facial-geometry capture by always-on wearables — [National Law Review](https://natlawreview.com/article/texas-ag-opens-investigation-meta-glasses-reviving-biometric-privacy-pressure-meta)

### Inferences
- **Threat model (UHNW-specific):**
  1. Leak or exfiltration of near-nude or underwear try-on imagery, leading to extortion or sextortion and reputational damage.
  2. Deepfakes built from high-fidelity face and body models.
  3. Home-interior imagery revealing safes, art, layout, routines and children, enabling burglary, kidnapping or stalking.
  4. Wardrobe inventory revealing wealth and travel patterns.
  5. Insider risk from in-home teams: theft of items, covert photography, gossip or press leaks.
  6. Compromise of the always-on camera device.
  7. Legal compulsion (subpoenas in divorce or litigation) for stored imagery.
  8. Vendor or API breach.
- **Reference architecture:**
  - All person imagery processed on the device's edge GPU; store only a parametric body model, not raw frames.
  - Garments digitised against neutral backdrops, with background removal on the device.
  - Encryption at rest using hardware-backed keys held by the client or family office.
  - No default cloud backup of person data. If cloud GPUs are needed, run them in a single region with zero data retention under contract, plus encrypted transit and ephemeral storage.
  - A physical camera shutter and a hard-wired recording indicator; a "guest mode" that keeps the camera off.
  - Signed firmware with a published vulnerability-disclosure policy (expected under CRA/PSTI).
  - Remote access for support only when the client initiates it, and only through a time-limited session.
  - A one-click deletion workflow with a deletion certificate.
- **Assurance standards:**
  - SOC 2 Type II (AICPA Trust Services Criteria) and/or ISO/IEC 27001:2022 certification, plus ISO/IEC 27701 (privacy) and possibly ISO/IEC 42001 (AI management) for EU and Gulf enterprise-grade buyers.
  - Annual penetration tests of the mirror and the app.
  - Family offices commonly send vendor security questionnaires (hypothesis to verify), and a SOC 2 report shortens those reviews.
- **Insurance program to quote with a broker:**
  - Cyber liability covering first and third party, extortion/ransom, privacy regulatory defence and media liability (deepfakes).
  - Tech E&O / professional liability.
  - CGL plus products liability for a heavy wall-mounted display; anchoring failures are a bodily-injury risk.
  - Bailee's customer or inland-marine coverage for client garments in the business's care, custody or control. Standard CGL forms are generally understood to exclude such property; verify with a broker.
  - Crime or fidelity coverage including third-party (client) property, which functions as bonding.
  - Workers' compensation and hired/non-owned auto for teams moving garments.
- **Operational trust controls:**
  - Two-person rule in the home; no personal phones in the capture area; company devices with MDM.
  - Photographed condition reports at intake and return, and chain-of-custody logs.
  - Garments stay in the home where possible. On-site digitisation avoids most bailee exposure.
  - NDAs with liquidated damages; FCRA-compliant background checks with re-screening.
  - Discreet unbranded vehicles; client codenames in internal systems.

### Gaps
- Not found: family-office and UHNW cyber-incident statistics (for example Deloitte or J.P. Morgan family-office surveys); SOC 2 and ISO 27001 cost benchmarks; 2026 cyber and E&O premium benchmarks for small tech firms; bailee or inland-marine premium rates for high-value garments; fidelity bond costs; background-check costs; documented UHNW or family-office vendor security norms (questionnaires, required certifications). The search budget was exhausted and the insurer and industry hosts were blocked.

---

## 9. IP: 3D digital replicas of designer garments (personal use vs commercial display), trademark, design right and copyright

### Takeaway
In the US, garment shapes and cuts are generally not protected by copyright (the useful-article doctrine), but separable 2D artwork such as prints, graphics and logos is (*Star Athletica*). Trademark liability needs use in commerce, so private renders shown only to the owner carry low risk, while marketing renders showing logos do not. In the EU, the 2024 design reform expressly covers digital forms of products. Private, non-commercial acts remain exempt, but a business making digital replicas for a fee is acting commercially. The safest model is client-owned, non-reusable assets with no brand marks in marketing.

### Cited Findings
- **US copyright.**
  - A "useful article" has an intrinsic utilitarian function. Its design is protected only to the extent it has pictorial, graphic or sculptural features that can be identified separately from, and exist independently of, its utilitarian aspects — [17 U.S.C. §101 †](https://www.law.cornell.edu/uscode/text/17/101)
  - *Star Athletica, L.L.C. v. Varsity Brands, Inc.*, 580 U.S. 405 (2017): a feature of a useful article is protectable if it can be perceived as a 2D or 3D work of art separate from the article and would qualify as a protectable PGS work on its own. The holding does not stop anyone from making a uniform of identical shape, cut and dimensions — [Star Athletica †](https://supreme.justia.com/cases/federal/us/580/15-866/)
  - §113(c) allows pictures and photographs of useful articles bearing copyrighted works, but only in advertisements, commentaries or news reports related to the articles' distribution or display. It is a narrow limitation — [17 U.S.C. §113 †](https://www.law.cornell.edu/uscode/text/17/113)
- **US trademark.** Infringement and false endorsement require use in commerce likely to cause confusion — [15 U.S.C. §1114 †](https://www.law.cornell.edu/uscode/text/15/1114); [§1125 †](https://www.law.cornell.edu/uscode/text/15/1125); [§1127 "use in commerce" †](https://www.law.cornell.edu/uscode/text/15/1127)
- **EU design reform.** Regulation (EU) 2024/2822 amends the Community design regulation and has applied since 1 May 2025:
  - "product" now covers items whether embodied in a physical object or materialising in digital form;
  - the design right now covers creating, downloading, copying and sharing or distributing any medium or software that records the design to enable a product to be made (the 3D-printing provision);
  - the exception for acts done privately and for non-commercial purposes is retained.
  Directive (EU) 2024/2823 aligns national design laws — [Reg. (EU) 2024/2822 †](https://eur-lex.europa.eu/eli/reg/2024/2822/oj); [Dir. (EU) 2024/2823 †](https://eur-lex.europa.eu/eli/dir/2024/2823/oj)
- **EU trademark.** Infringement requires use "in the course of trade" (EUTMR Art. 9) — [Reg. (EU) 2017/1001 †](https://eur-lex.europa.eu/eli/reg/2017/1001/oj)
- **UK.**
  - CDPA 1988 s.51: making an article to a design document is not copyright infringement for designs that are not themselves artistic works — [CDPA s.51 †](https://www.legislation.gov.uk/ukpga/1988/48/section/51)
  - UK unregistered design right exempts private, non-commercial acts — [CDPA s.244A †](https://www.legislation.gov.uk/ukpga/1988/48/section/244A)
  - Registered designs have the same exemption — [Registered Designs Act 1949 s.7A †](https://www.legislation.gov.uk/ukpga/Geo6/12-13-14/88/section/7A)

### Inferences
- **Personal-use replicas (low risk).** A 3D model of a client's own garment, viewed privately by the owner, poses low practical IP risk: no use in commerce or course of trade for trademark purposes, the private-use design exceptions, and no copyright in garment shape. The residual risk is copying separable copyrighted prints or graphics into textures, done by a business for a fee. That is a commercial act, and the US has no general private-copying exception, so the fair-use outcome is uncertain.
- **Higher-risk activities:**
  1. Reusing one client's digitised designer piece for other clients, building a shared asset library. That commercially exploits replicas of designs and prints and creates EU digital-product design-right exposure after the reform.
  2. Showing brand logos or recognisable designer pieces in the company's marketing (false endorsement or association).
  3. Selling or licensing the assets, for example into games or social AR.
  4. Using brand-supplied images or 3D files beyond their license terms.
- **Mitigations:**
  - Contracts state that assets are the client's and are processed solely for the client's personal use.
  - No cross-client reuse without a brand license.
  - Logo-free demo content, or official brand partnerships. Some brands supply official digital twins under license (to verify).
  - Watermark or C2PA-tag renders, which also helps with AI Act Art. 50 marking.
- **Upside.** Luxury brands increasingly offer official digital assets, so a brand-partnership channel could turn IP risk into a supply source (hypothesis; demand and competition are covered by other researchers).

### Gaps
- Not verified this session: the appellate outcome of *Hermès Int'l v. Rothschild* (MetaBirkins; S.D.N.Y. jury verdict in 2023), which is the key US precedent on digital replicas of luxury goods; CJEU applied-art copyright developments (*Cofemel* C-683/17 and the pending or decided *Mio/konektra* references); luxury brands' terms of sale or use on photographing and digitising goods; whether US design patents (35 U.S.C. §171) could reach on-screen renders.

---

## 10. Insurance angle: do HNW insurers recommend or require inventories? Could digitization lower premiums or speed claims?

### Takeaway
I could not source insurer guidance from Chubb, PURE, AIG Private Client or Hiscox. The search budget ran out before these queries, and insurer and Insurance Information Institute pages were blocked. The plausible value proposition is that a digitized, timestamped, condition-documented wardrobe inventory (with receipts, serial numbers and appraisals) speeds claims and supports correct scheduling of high-value items. Any premium discount is unverified and should be treated as unlikely until an insurer confirms it.

### Cited Findings
- No insurer-specific findings were obtained in this session (see Gaps). The adjacent legal point that is cited, that standard liability coverage does not handle client goods in the business's custody, appears in Section 8 as a broker-verification item.

### Inferences
- **Hypotheses to test with HNW brokers and carriers:**
  1. HNW carriers' valuable-articles and collections coverage usually requires appraisals or receipts to schedule jewelry, watches, furs and handbags. A professional digital inventory (photos, provenance, serials, purchase records, condition reports) could make scheduling and claims easier.
  2. Carriers are more likely to credit physical protection (alarms, safes) than inventories. A digitization service probably will not cut premiums directly, but could cut claims friction and under-insurance.
  3. The business could partner with brokers or appraisers by exporting an "insurance-grade inventory report".
  4. A positioning caution: making the inventory itself a high-value security asset increases breach consequences (Section 8). Insurer exports should be client-controlled and encrypted.

### Gaps
- Not verified: Chubb, PURE, AIG Private Client and Hiscox guidance on home or wardrobe inventories; scheduling requirements and thresholds for handbags and couture; appraisal frequency recommendations; whether any carrier offers credits for professional inventories; claims-settlement time data with and without inventories. All need direct insurer or broker sources. Hosts to allow: chubb.com, pureinsurance.com, aig.com, hiscox.com, iii.org.

---

## 11. Synthesis for the model: unit-economics input sheet and consolidated risk register

### Takeaway
Variable costs are dominated by on-site labor and 3D asset creation: $50–$500+ per 3D garment against roughly $0.03–$0.38 per hosted try-on image. Fixed per-install hardware runs about $7k–$29k for 2D mirrors and $22k–$87k for 3D showpieces before millwork, with volatile GPU pricing. The highest-severity risks are intimate-imagery breach or insider leak, unconsented face-geometry capture (BIPA/CUBI), and garment custody loss. All three can be largely designed out with edge-only processing, consent gating and on-site digitization.

### Cited Findings
- Load-bearing input numbers (details and further sources in Sections 1–5):
  - QM98C 98" portrait-capable display: $5,450–$8,999 — [Samsung US](https://www.samsung.com/us/business/displays/4k-uhd/qm-series/qmc-series-98-lh98qmcebgcxza); [SHI](https://www.shi.com/product/48724400/98-INCH-COMMERCIAL-4K-UHD-DISPLAY-500-NIT)
  - Femto Bolt: $418 — [Orbbec store](https://store.orbbec.com/products/Femto-Bolt)
  - RTX 5090: about $3,695–$3,700 US retail in 2026 (MSRP $1,999) — [Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/usd3-700-rtx-5090-gpus-have-found-new-homes-after-sitting-on-us-retailers-shelves)
  - DGX Spark: $4,699 (from 23 Feb 2026), later $6,950 — [Tom's Hardware](https://www.tomshardware.com/desktops/mini-pcs/nvidia-dgx-spark-gets-18-percent-price-increase-as-memory-shortages-bite-founders-edition-now-usd4-699-up-from-usd3-999); [ServeTheHome](https://servethehome.com/nvidia-dgx-spark-64gb-launched-and-big-128gb-gb10-price-increases)
  - RTX PRO 6000: $13,250 to $16,000 — [Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/nvidia-raises-rtx-pro-6000-blackwell-gpu-pricing-to-usd13-250-55-percent-increase-over-msrp-in-a-years-time); [igor'sLAB](https://www.igorslab.de/en/nvidia-rtx-pro-6000-blackwell-16000-dollar-96-gb-workstation-gpu-price-increase/)
  - Looking Glass 86" HLD: $20,000 list — [Looking Glass](https://lookingglassfactory.com/hld-overview)
  - Proto: $29k–$65k — [Entrepreneur](https://entrepreneur.com/business-news/proto-hologram-boxes-project-3d-images-like-the-jetsons/480494)
  - Scanners: EinScan H2 $4,999–$5,299; Artec Eva $19,800; Artec Leo $34,800–$38,300 — [MatterHackers](https://www.matterhackers.com/store/l/einscan-h2-handheld-hybrid-3d-scanner); [Javelin](https://www.javelin-tech.com/3d/3d-scanners/artec-3d-scanner-price-list/); [MatterHackers Leo](https://www.matterhackers.com/store/l/artec-leo-3d-scanner/sk/M7ARZJX8)
  - Software: RealityScan $0 below $1M revenue, then $1,250/seat/year; Polycam Business $400/user/year; Browzwear Freelancer $750/year — [RealityScan](https://www.realityscan.com/license); [Polycam](https://poly.cam/fr-fr/business-plan); [Browzwear](https://browzwear.com/pricingplans)
  - Labor: 3D garment marketplace rates $30–$65/hour or $50–$100 per simple garment — [Teal](https://www.tealhq.com/job/clo-3d-artist_7ea1a7bf0990ef53a5849a39aa7cf0421d2d6); [Fiverr](https://fiverr.com/eudooria/create-high-quality-3d-clothing-in-clo3d)
  - Photography: ghost-mannequin shoot and edit $25–$120 per image — [FixAnyPhoto](https://fixanyphoto.com/guide/the-ghost-mannequin-photo-editing-cost)
  - Organizers: NYC premium $225 + $125/hour; London £40–£50/hour — [New York at Home](https://newyorkathome.squarespace.com/about); [Houzz](https://www.houzz.co.uk/professionals/home-storage-designers-and-professional-organisers/declutter-on-demand-professional-organisers-pfvwgb-pf~1706852681)
  - Try-on APIs: FASHN $0.075; Kling $0.07 (retired) / $0.028 (Image 3.0); Vertex about $0.06 (unverified) — [FASHN](https://help.fashn.ai/plans-and-pricing/api-pricing); [Kling](https://kling.ai/document-api/pricing/base/image.md); [Bifrost/Maxim](https://www.getmaxim.ai/bifrost/model-library/compare/vertex_ai/virtual-try-on-001)
  - Cloud H100: $1.87–$6.15/hour — [AIMultiple](https://aimultiple.com/gpu-index)
  - Integrator labor: $106.67/hour installation, $114.28/hour service (2023) — [CE Pro](https://www.cepro.com/business-support/research/ce-pro-integrator-wage-salary-pay-study-findings/)
- Legal hooks for the register:
  - BIPA §§15, 20 and the *Clay* retroactivity ruling — [740 ILCS 14 †](https://www.ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004&ChapterID=57); [Sidley](https://datamatters.sidley.com/2026/04/08/seventh-circuit-limits-potential-damages-under-bipa-holds-2024-amendment-applies-retroactively/)
  - CUBI's $25,000 per violation — [Texas AG](https://www.texasattorneygeneral.gov/consumer-protection/file-consumer-complaint/consumer-privacy-rights/biometric-identifier-act)
  - GDPR Arts. 9, 35 and 83 — [GDPR †](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
  - AI Act Art. 50 and Recital 16 — [AI Act †](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)
  - Try-on litigation trend — [Bloomberg Law](https://news.bloomberglaw.com/litigation/amazon-fails-to-shed-class-status-in-virtual-try-on-privacy-suit); [Law360](https://www.law360.com/articles/2499706)

### Inferences
**A. Unit-economics input sheet (ranges; my synthesis of Sections 1–5)**

| Input | Low | High | Notes |
|---|---|---|---|
| Mirror hardware and install, 2D (Tier A/B, excluding glass, millwork, host PC) | $6.7k | $29k | GPU price volatile in 2026; add escalation clause |
| Mirror hardware and install, 3D showpiece (Tier C) | $22k | $87k | Proto is quote-only; HLD 86" $15k–$20k |
| Two-way glass, millwork, custom frame | Quote | Quote | Gap; Séura and Electric Mirror custom |
| Capture kit per team (one-time) | about $6k | about $67k | EinScan H2 + cameras → Artec Leo + Eva or Libre |
| Software per seat per year | about $1.6k | Enterprise quote | CLO Individual (implied about $450), Browzwear $750, Polycam $400, RealityScan $0 → $1,250 |
| On-site team billing benchmark (NYC) | $350/hour (lead + assistant) | — | NYC organizer wage about $51/hour suggests margin |
| 2D per-item benchmark | $0.79–$5 (editing only) | $25–$120 (shoot + edit) | Per image |
| 3D per-garment labor | $50–$100 (simple, offshore marketplace) | $250–$500+ (complex; hypothesis) | Main variable cost driver |
| Hosted try-on API per image | about $0.028 | about $0.375 | Privacy cost dominates; prefer on-device |
| Cloud GPU per hour (offline processing) | about $1.87 (H100) | about $10.58 (B200 on AWS) | Bursty use only |
| Service plan norm (integrators) | 5% of installed price per year | 8% of installed price per year | Floor for a luxury membership |

**B. Consolidated risk register (severity and likelihood are my qualitative judgments)**

| # | Risk | Trigger / jurisdiction | Severity | Likelihood (unmitigated) | Legal hook | Key mitigations |
|---|---|---|---|---|---|---|
| R1 | Face-geometry capture without written release | Mirror face tracking or recognition (IL, TX, WA, CO) | High | Medium–High | BIPA §15(b), §20; CUBI; MHMDA; CO HB24-1130 | Pre-capture e-consent per person; enrollment-gated sessions; no persistent face templates or local-only templates; legal review per state |
| R2 | Bystander capture (children, staff, guests) | Always-on camera in the home | High | Medium | Same as R1; GDPR Art. 9 | Person-gating, on-device blurring, physical shutter, guest mode, children excluded by default |
| R3 | Body model treated as health or sensitive data | EU/UK, CA, WA | Medium | Medium | GDPR Arts. 4(15), 9; CCPA sensitive data; MHMDA | Explicit consent, DPIA, store parametric model only, purpose limitation |
| R4 | Retention or deletion failure | All | Medium | Medium | BIPA 3-year cap; CUBI 1 year after purpose; GDPR Art. 17 | Written public retention schedule; auto-delete 12 months after last interaction; deletion certificates |
| R5 | Third-party API disclosure or cross-border transfer | Using FASHN, Vertex, Kling, etc. | High | High if used | BIPA §15(d); GDPR Chapter V; Gulf PDPLs | On-device inference; zero-retention DPAs; avoid high-risk jurisdictions |
| R6 | Breach of intimate or home imagery, leading to extortion or deepfakes | Any storage or transit | Critical | Low–Medium | GDPR Arts. 32–34; CCPA §1798.150; BIPA §15(e) | Edge-only processing, client-held keys, SOC 2 / ISO 27001, penetration tests, cyber insurance with extortion and media cover |
| R7 | Insider misconduct by field team (theft, covert photos, leaks) | In-home sessions | High | Low–Medium | Tort and contract; FCRA governs vetting | FCRA-compliant screening, crime/fidelity bond, NDAs, two-person rule, no personal devices |
| R8 | Damage or loss of client garments in custody | Off-site handling or transport | High (items often worth $10k+) | Medium | Bailment law; CGL care-custody-control gap (verify) | Digitise on-site; bailee/inland-marine cover; condition reports; handling SOPs |
| R9 | Physical injury from a 98" display or Proto unit (falls, tip-over) | Install | High | Low | Products liability, CGL | Certified installers, structural assessment, anchoring, products cover |
| R10 | EU AI Act transparency and prohibition missteps | EU deployments | Medium | Low–Medium | Art. 50(2) marking; Art. 5(1)(g); Annex III emotion recognition | C2PA/watermark renders; no inference of protected attributes or mood |
| R11 | Connected-device security non-compliance | EU/UK/CA markets | Medium | Medium | CRA, RED DA 2022/30, UK PSTI, Cal. §1798.91.04 | Secure-by-design firmware, unique credentials, vulnerability disclosure policy, support-period statement |
| R12 | IP claims over replicas, logos in marketing, asset reuse | Marketing and asset library | Medium | Low | Lanham §§1114/1125; EU Reg. 2024/2822; copyright in prints | Client-owned assets, no cross-client reuse, logo-free marketing, brand licenses |
| R13 | Try-on litigation (class action) naming the business as tech vendor | US, IL especially | High (reputational) | Medium | BIPA; 7th Cir. trend | Indemnities with brand partners, consent flows, litigation-ready records |
| R14 | Regulatory flux (UAE regulations pending, Saudi amendments, CO details, EU omnibus) | Gulf, EU, US states | Medium | High | PDPLs; AI Act omnibus | Local counsel; design to the strictest common standard; monitoring |
| R15 | Hardware cost spikes (GPU / memory shortage) | All quotes | Medium | High (2026) | Contract | Price-escalation clauses; buy at order; component-flexible designs (Spark / Thor / 5090) |
| R16 | API or model deprecation (Kling VTO retirement scheduled for Sept 2026; Google VTO deprecation reportedly 2027) | Hosted models | Medium | High | Contract | Model-agnostic pipeline; self-hosted models |
| R17 | Inventory data used against the client (subpoena in divorce or litigation; wealth exposure) | Stored inventories | Medium | Low | Discovery rules | Minimise retention; client-held keys; transparency on legal process |

### Gaps
- The input sheet has no sourced values for millwork and two-way glass, host PCs, rigs, turntables and forms, storage, video try-on, insurance premiums, SOC 2 and ISO costs, or vetting and bonding costs. See the Gaps in Sections 1–4, 8 and 10.
- Severity and likelihood ratings are qualitative judgments, not actuarial estimates.
- To close the remaining gaps in a follow-up session, these hosts need to be allowed: eur-lex.europa.eu, aws.amazon.com, iii.org, chubb.com, pureinsurance.com, insureon.com, cepro.com, classaction.org, bloomberglaw.com, dicellolevitt.com, javelin-tech.com, help.fashn.ai, servethehome.com, notebookcheck.net. A new search budget is also needed.
