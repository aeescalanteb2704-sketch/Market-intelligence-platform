# Garment & Accessory Digitization for an In-Home Luxury Wardrobe Service (state of play, late 2026)

*Research conditions (read first): The shared web-search budget ran out mid-research. This session's network also blocked direct page fetches from arxiv.org, clo3d.com, single-market-economy.ec.europa.eu and crm.wearfits.com. **Every finding below therefore comes from search-engine result summaries of the cited URLs, not from reading the full pages.** Where one summary drew on several pages, all are cited and marked "(grouped)". That means the exact page carrying each number was not confirmed one by one. Information older than 2025 is flagged. Anything not backed by a source is in "Inferences" (analyst judgement) or "Gaps".*

## 1. Capture technologies: photogrammetry, structured-light scanners, phone LiDAR/apps, NeRF and 3D Gaussian splatting (strengths, weaknesses, portability)

### Takeaway
Multi-view photography gives clothing the best fabric texture and is the most portable capture method. That covers photogrammetry, including phone apps. Handheld structured-light scanners give tighter geometry: Artec Eva costs about $19.8k and Artec Leo about $29.8k–$38.3k. But they struggle with black, shiny and transparent surfaces and are usually helped by matte or contrast spray, which can't be used on a client's couture. Gaussian splatting produces photoreal views but bakes in the lighting. It can't be simulated unless it is bound to a cloth mesh, and so far that needs studio-grade multi-view capture (research systems: Gaussian Garments 2024, PGC at CVPR 2025). Every static method records only one draped state of a garment on one form.

### Cited Findings
**Structured-light handheld scanners (Artec)**
- Artec Eva lists at $19,800; the budget Eva Lite at $9,800 (an older Matterhackers table showed $9,900). Prices are dated and vary by retailer — [Aniwaa Eva review](https://www.aniwaa.com/review/3d-scanners/review-the-artec-eva-a-powerful-handheld-3d-scanner/); [Matterhackers Eva](https://www.matterhackers.com/store/l/artec-eva-3d-scanner); [Matterhackers Eva Lite](https://matterhackers.com/store/l/artec-eva-lite-3d-scanner) (grouped).
- 3DNatives' test puts the Artec Leo base price at $29,800 (€26,700). Matterhackers listings show $34,800 and $38,300 — [3DNatives Lab test](https://www.3dnatives.com/en/3dnatives-lab-testing-the-artec-leo-3d-scanner-150320214/); [Matterhackers Leo](https://www.matterhackers.com/store/l/artec-leo-3d-scanner/sk/MY5TQJ0S).
- All3DP: the Leo "really struggled with anything transparent, black, or shiny." 3DNatives: "dark, transparent or shiny parts can be difficult to scan" — [All3DP Leo review](https://all3dp.com/1/artec-leo-review-3d-scanner-specs-price/); [3DNatives](https://www.3dnatives.com/en/3dnatives-lab-testing-the-artec-leo-3d-scanner-150320214/).
- Artec markets the Eva as handling "objects with black and shiny surfaces" — [Artec Eva page](https://www.artec3d.com/portable-3d-scanners/artec-eva). Contradicted by independent reviews, which say shiny or slightly transparent objects are where the Eva shows its drawbacks and recommend contrast spray — [3DPrint.com home review](https://3dprint.com/276105/home-review-of-the-artec-eva-3d-scanner-and-artec-studio-15-software/); [antonmansson.com review](https://www.antonmansson.com/3d-scanner-reviews/artec-eva) (grouped).
- The Eva does not work under bright daylight. The Leo's projected pattern is invisible, so it can scan in sunlight. Sources disagree on whether the Leo's projector is laser or structured light — [Aniwaa](https://www.aniwaa.com/review/3d-scanners/review-the-artec-eva-a-powerful-handheld-3d-scanner/); [All3DP](https://all3dp.com/1/artec-leo-review-3d-scanner-specs-price/); [3DNatives](https://www.3dnatives.com/en/3dnatives-lab-testing-the-artec-leo-3d-scanner-150320214/) (grouped).

**Photogrammetry vs structured light vs LiDAR on garments**
- A 2022 thesis on costume digitization found that structured light gave "high precision of geometry, but had lower resolution of texture and color." Photogrammetry gave "photorealistic texture and color, but lower accuracy of geometry" — [UMN Conservancy thesis](https://conservancy.umn.edu/items/569bce20-82c8-4150-bea0-43f2be91221a) (pinning this finding to this URL relies on the search summary).
- Heritage research: 3D scanning historical costumes is "a much more difficult undertaking than digitizing typical objects" because the garments are limp and change shape when moved. Scanning garments laid flat made it hard to join the front and back scans — [Heritage Science (2021)](https://link.springer.com/doi/10.1186/s40494-021-00544-x).
- A garment-digitization patent says complex garment geometry makes shape reconstruction "very challenging," and "in some cases it might be impossible to digitise a garment with reflective sequins or translucent material with a passive optical sensor" — [US patent 10636206](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10636206).
- Field evidence pointing the other way: Queenly, a formal-dress marketplace, reported that Polycam photogrammetry "yielded accurate 3D models" whether scanning "opaque, transparent, sequined, or patterned fabrics." Phone LiDAR "lost much of the embroidery and detail" that photogrammetry kept. The post is undated in the results — [Queenly Engineering (Medium)](https://medium.com/queenly-engineering/high-resolution-3d-models-of-formal-dresses-using-lidar-and-photogrammetry-efe559041041).
- Business of Fashion: brands can now make detailed 3D captures of products quickly and routinely, and Apple has built object-capture tools into its operating systems. A Covision Media co-founder says one 3D asset can feed many kinds of content — [BoF](https://Businessoffashion.com/articles/technology/why-fashion-is-rushing-to-create-3d-captures-of-its-products/). Brands are "regularly capturing digital 3D versions of their products with little more than an iPhone" — [The Future Party](https://futureparty.com/fashion-brands-3d-captures-products).
- Pictofit (Reactive Reality) says retailers can use existing photo studios for 3D capture of garments, at "about 3 minutes per item." It combines AI, photogrammetry and image-based rendering to turn 2D images into 3D in about 3 minutes. These are vendor claims; no independent validation was found — [TU Graz start-up page](https://www.tugraz.at/fakultaeten/csbme/start-ups/reactive-reality); [Startups Magazine](https://startupsmagazine.co.uk/?p=27378). Pictofit can also turn existing product photos into virtual garments — [Shopify community post](https://community.shopify.com/t/introducing-virtual-try-on-for-fashion-apparel-stores/188590/1).
- Patent background: garment digitization by 3D reconstruction from silhouettes in multiple camera views, and/or fast depth-fusion scanning — [US patent 8364561](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8364561).

**Gaussian splatting / neural representations**
- Gaussian Garments (arXiv 2409.08189, Sept 2024) pairs a triangle mesh with a Gaussian texture. It registers the mesh to multi-view video using Gaussian-splatting photometric optimization, then fine-tunes a graph neural network so the simulated behaviour matches real footage. The assets can be combined into outfits and resized to different body shapes — [arXiv](https://arxiv.org/html/2409.08189v1); [MPI-IS project page](https://is.mpg.de/ps/projects/reconstructing-simulation-ready-clothing-with-photo-realistic-appearance-from-multi-view-video).
- PGC, "Physics-Based Gaussian Cloth from a Single Pose" (CVPR 2025), claims to be the first method to reconstruct high-quality simulation-ready garments from a single frame of a multi-view capture. It renders far-field shading with PBR and fine surface detail with Gaussian splats — [arXiv 2503.20779](https://arxiv.org/html/2503.20779v1); [CVPR 2025 poster](https://cvpr.thecvf.com/virtual/2025/poster/32945).
- GarmentGS (ICMR 2025) uses point-cloud guidance and flattened 2D Gaussian disks to reconstruct non-watertight garments. It targets geometry, not simulation — [arXiv 2505.02126](https://arxiv.org/pdf/2505.02126v2) (URL attribution per search summary).

### Inferences
- The practical in-home "3D visual" kit is a mirrorless/DSLR camera (or high-end phone) shooting a dress form on a turntable inside a portable light tent, processed with photogrammetry or splatting software. A handheld structured-light scanner is a secondary tool for shoes and matte leather bags; reviews say the Leo works in daylight. Studio multi-camera synchronized rigs and video domes, of the kind used in Gaussian Garments-style research, are not realistically portable into a residence.
- Matte or contrast spray is the standard fix for structured light on shiny or black surfaces, and it is unacceptable on client-owned luxury goods. So structured light cannot handle black satin, patent leather or polished metal without touching the item.
- Splat/NeRF assets look photoreal from the captured viewpoints but carry the client's room lighting and no physics. That suits a "view the item in 3D" catalogue layer, not try-on.
- Garments are limp and front/back scans are hard to merge, so a garment has to be mounted on a form (ghost mannequin or dress form) to get a stable 3D shape. The form's shape then becomes part of the asset (see Q2).

### Gaps
- 2026 capabilities, pricing and garment-specific quality of Polycam, Luma and Scaniverse could not be verified because the search budget ran out. Background knowledge, not verified this session: Luma AI has shifted towards generative video; Scaniverse moved with Niantic's spin-out (Niantic Spatial); Polycam supports both photogrammetry and Gaussian splats.
- No NeRF-specific garment capture source was retrieved.
- No quantitative accuracy comparison (mm error, texture fidelity) of photogrammetry, NeRF, 3DGS and structured light on real garments was found.
- No prices or specs were found for Shining3D EinScan, Creaform, Artec Micro, or portable apparel turntable/mannequin rigs (e.g., PhotoRobot, Orbitvu).
- No source specifically addressed capturing fur.

## 2. Why a static scan is not enough to "try on", and how CLO / Marvelous Designer, Browzwear VStitcher, Style3D and Optitex represent garments

### Takeaway
The major garment CAD/simulation tools all represent a garment the same way: 2D pattern pieces, seam/stitch relationships, and per-fabric physical parameters, simulated onto an avatar. The parameters are stretch in warp/weft/bias, bending, shear, weight/density and thickness, plus friction and damping. A scan is only the deformed outer surface of one balanced state: one form, one pose, under gravity. It has no rest shape, no construction and no material behaviour. Draping it on a different body or animating it needs a pattern-based twin, or a research-grade reconstruction that recovers patterns and physics.

### Cited Findings
- CLO's Fabric Kit measures weight and thickness, bending strength and stretch. Swatches are cut in weft, warp and bias, each 220 mm × 30 mm, and the results go into CLO's "Emulator Mode" — [CLO Fabric Kit Manual](https://support.clo3d.com/hc/en-us/articles/360041074334-Fabric-Kit-Manual).
- Browzwear's Fabric Analyzer (FAB) measures a fabric's thickness, stretch and bend and loads the values automatically into VStitcher and Lotta — [Browzwear FAB](https://browzwear.com/products/fabric-analyzer); [Browzwear help](https://help.browzwear.com/en/articles/13065916-fabric-analyzer).
- A 2025 study of woven fabrics in 3D simulation used tensile elongation (warp and weft), shear stiffness, bending stiffness, specific weight and thickness as inputs. It names Lectra, Optitex, Assyst, CLO3D and Browzwear as the leading CAD systems — [PMC 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12349057/).
- Image2Garment (2026) says simulating a garment requires stretch and bend stiffness, density and damping, and that estimating these from an in-the-wild image is very hard (few viewpoints, ambiguous drape cues, no direct supervision). It says earlier methods "either need multi-view capture and differentiable simulation, or predict only garment geometry" — [arXiv 2601.09658](https://arxiv.org/html/2601.09658v4).
- Research that makes captures simulation-ready has to add physics explicitly. Gaussian Garments fine-tunes a GNN on real multi-view video before its assets can be resized to new bodies — [arXiv 2409.08189](https://arxiv.org/html/2409.08189v1). A 2026 paper is titled "ReWeaver: Towards Simulation-Ready and Topology-Accurate Garment Reconstruction" — [arXiv 2601.16672](https://arxiv.org/html/2601.16672).
- Style3D Studio's AI Garment outputs "2D pattern pieces and a 3D garment," i.e. a pattern-based representation — [Style3D blog](https://www.style3d.com/blog/what-is-ai-pattern-generation-for-fashion-design/). Marvelous Designer's Pattern Drafter builds a pattern from real-world measurements — [CG Channel, MD 2025.1](https://www.cgchannel.com/2025/08/clo-virtual-fashion-releases-marvelous-designer-2025-1/).
- Optitex's help pages document a "Measure Bending" procedure in its fabric-testing module (only the title and URL were seen) — [Optitex help](https://help.optitex.com/1382687/Content/FTU/Measure_Bending.htm).
- A U3M material package can include a physics.json file holding FAB-calculated physics data — [Browzwear About U3M](https://browzwear.com/about-u3m).
- Positioning: Browzwear "tends to show up in larger, more enterprise-driven environments" and is more technical and production-oriented, often tied into manufacturing. CLO is the more designer-facing tool — [The 3D Artist guide (2026)](https://3dartist.substack.com/p/the-ultimate-guide-for-3d-fashion).
- Hidden tailoring layers can be modelled: Chargeurs' "digital interlinings" are used in CLO — [Colorp](https://www.colorpglobal.com/news/digital-interlining-the-hidden-layer-of-3d-digital-fashion-design/).

### Inferences
- A dress scanned on a size-4 form records that form's shape, the gravity sag and how the fabric happened to settle. Re-dressing a size-8 client avatar, or animating a walk, needs the garment's undeformed pattern (rest lengths and areas), its seam topology and its material parameters. Recovering these from a scan is underdetermined, because stiffness, weight and cut can offset each other. That is why it remains a research problem.
- Tailored garments carry internal structure that no surface capture can see: canvas, interlining, shoulder pads, couture boning. A sim-ready twin of a bespoke jacket or a couture gown needs a pattern-maker's judgement, not just capture.
- This suggests three distinct product tiers: (a) photos. (b) Static 3D, which fully serves rigid items but gives garments only a viewable object or a "skinned" pseudo-try-on with no real cloth physics. (c) Pattern-based twins for true cloth dynamics. Rigid accessories (shoes, structured bags, jewelry, watches) need only tier (b) plus attachment and rigging, with cloth or chain simulation for straps and chains.

### Gaps
- Style3D's and Optitex's internal parameter sets, and how each tool handles friction and damping, could not be verified (search budget).
- No study was found comparing re-draping a scanned mesh by non-physical skinning against pattern-based simulation for perceived try-on realism.

## 3. Fabric property measurement devices, material formats, and estimating physics from composition, drape tests or video

### Takeaway
Physical testers need cut standard swatches (CLO: 220×30 mm in three directions). That makes them destructive and unusable on finished client garments unless spare fabric exists. This applies to the CLO Fabric Kit and Browzwear FAB; Style3D's analyzer was not verified. Appearance capture is a separate step. Vizoo xTex (A4 size, 1–2 min per capture, DSLR-based) is fairly portable. X-Rite TAC7 (139 kg, AxF output, reportedly about €150k) is a lab instrument. Research can estimate fabric physics from a drape photo, video or single image: Bayesian differentiable physics from a Cusick drape photo (CVPR 2024), SAFT from monocular video (2025), Image2Garment from one image (2026). But no CLO, Browzwear or Style3D product was found that ships this as a validated feature.

### Cited Findings
**Physical testers**
- The CLO Fabric Kit is an ancillary service offered only to companies that have bought CLO for Business; pricing is by quote — [CLO Fabric Kit supplemental terms](https://support.clo3d.com/hc/en-us/articles/360039082713-Fabric-Kit-Warranty).
- A search snippet of CLO's Fabric Digitization Service page shows a "$60" digitization price. The page could not be opened, so the unit (probably per fabric) is unconfirmed — [CLO Fabric Digitization Service](https://www.clo3d.com:443/en/enterprise/fabric-service).
- The test protocol uses swatches of 220 × 30 mm in weft, warp and bias. The stretch test measures extension under force, bending uses a separate device, and a badly mounted digital force gauge gives inaccurate force values — [CLO Fabric Kit Manual](https://support.clo3d.com/hc/en-us/articles/360041074334-Fabric-Kit-Manual).
- CLO says decorations make stretch and bending hard to measure for feather yarns and novelty yarns, and that loose openwork lace is also hard to measure — [CLO support](https://support.clo3d.com/hc/en-us/articles/40040576374425) (URL attribution per search summary).
- Browzwear FAB measures thickness, stretch and bend and is part of the Browzwear Open Platform; a FAB 2.0 manual is published — [Browzwear FAB](https://browzwear.com/products/fabric-analyzer); [FAB 2.0 manual](https://help.browzwear.com/en/collections/17211889-fab-2-0-manual). Browzwear also runs a Fabric Testing Service that delivers fabric libraries in U3M — [Browzwear help](https://help.browzwear.com/en/articles/13065971-fabric-testing-service-overview).

**Material formats**
- U3M was developed by Browzwear and Vizoo and is open-source. U3M v1.1 (July 2020, dated) added raw fabric physics measurement data, and packages can contain physics.json — [Browzwear About U3M](https://browzwear.com/about-u3m); [PRWeb: Vizoo U3M 1.1 (2020)](https://www.prweb.com/releases/vizoo-announces-the-release-of-u3m-version-1-1-with-fabric-raw-measurement-data-to-support-the-standardization-of-digital-materials-826283487.html).
- X-Rite TAC7 measures 74 × 74 × 172 cm, weighs about 139 kg and exports AxF files — [X-Rite TAC7](https://xrite.com/categories/appearance/tac7). X-Rite also sells TAC scanning as a service — [X-Rite TAC services](https://xrite.com/tac-services).

**Appearance (SVBRDF/PBR) scanners**
- Vizoo xTex A4 takes samples up to 21 × 29 cm, captures in 1–2 minutes and is DSLR-based — [Texprocess exhibitor listing](https://texprocess.messefrankfurt.com/frankfurt/en/exhibitor-search.detail.html/vizoo-gmbh/mf_1_0051898234_3648512_10000009202401.html). The xTex scanning service started at €19 per material in 2021 (dated) — [Digital Production (2021)](https://digitalproduction.com/2021/02/24/xtex-nahtlose-texturen/).
- A comparison by colormass (a 3D visualization firm, so possibly biased) calls Vizoo "budget friendly" but notes "No BRDF fitting (heuristic-only)," so PBR maps may need manual cleanup. It says Vizoo comes in several device sizes, with A2 the largest scan size, and calls the TAC7 "more expensive" — [colormass](https://www.colormass.com/technology/scanning/comparison-of-pbr-scanners).
- On TAC7 price, an Autodesk forum user had "heard numbers around 150k €," and a TAC scan service at "500 € per scan or something." This is hearsay from an old thread and unverified — [Autodesk VRED forum](https://forums.autodesk.com/t5/vred-forum/x-rite-and-tac-7-material-scanner/m-p/6645531).

**Estimating parameters without destructive testing (research)**
- Bhat et al. (SCA 2003, dated but foundational) estimated cloth simulation parameters from video of real fabric. They used simulated annealing to minimize frame-by-frame error, calibrated on small swatches — [Bhat et al. 2003](https://homes.cs.washington.edu/~seitz/papers/bhat-sca03.pdf).
- Ju & Choi (IEEE Access 2020) estimated simulation parameters from a static drape with neural networks. Feng et al. (ACM TOG 2022) learned bending stiffness from a drape tester. Both are cited in SAFT's references — [SAFT, arXiv 2509.08828](https://arxiv.org/pdf/2509.08828).
- DiffCloud (2022) combines differentiable point-cloud sampling with differentiable simulation to infer mass and stiffness by gradient descent from real point clouds — [arXiv 2204.03139](https://arxiv.org/html/2204.03139v2).
- "Bayesian Differentiable Physics for Cloth Digitalization" (CVPR 2024) estimates cloth properties from a single Cusick drape photo and learns distributions of plausible physical parameters — [CVPR 2024 paper](https://openaccess.thecvf.com/content/CVPR2024/papers/Gong_Bayesian_Differentiable_Physics_for_Cloth_Digitalization_CVPR_2024_paper.pdf).
- SAFT (2025) recovers the shape and appearance of fabrics from a template using differentiable physical simulation on monocular video. Only the title was verified — [arXiv 2509.08828](https://arxiv.org/pdf/2509.08828).
- Image2Garment (Jan 2026) fine-tunes a vision-language model to infer material composition and fabric attributes from a single photo. A lightweight predictor then maps those to physical parameters, feed-forward with no iterative optimization. It introduces the FTAG and T2P datasets and uses ChatGarment as its image-to-pattern backbone — [arXiv 2601.09658](https://arxiv.org/html/2601.09658v1).
- A 2024 systematic review of AI prediction of fabric properties and handfeel presents AI as an alternative to the traditional KES and FAST measurement systems — [Materials 2024 review (PMC)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11509711/).
- Patents exist on "generating training data for estimating material property parameter of fabric" (assignee not verified) — [US patent 11900582](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11900582).

### Inferences
- For a client's wardrobe the realistic route to physics is non-destructive:
  1. Read composition and fabric type from the care label.
  2. Estimate fabric weight, for example by weighing the garment and dividing by the estimated fabric area.
  3. Pick the nearest measured preset from a vendor or house library (U3M/CLO).
  4. Tune bending and stretch against a quick on-site hang or drape photo or video of the garment.

  This mirrors the drape-photo and video research above. Expect "plausible" rather than lab-grade fidelity, especially for couture novelty fabrics. The standard Cusick drape test itself uses a cut circular specimen (background knowledge), so the equivalent for client garments would be filming a garment area draped over a known support.
- Real swatches are sometimes available. Bespoke tailors and some ateliers keep cloth, and brands or mills could supply fabric data, so the service can request swatches for the most-loved pieces instead of cutting anything.
- For appearance, a Vizoo-style capture of a garment area that can lie flat (e.g., a back panel) is feasible in-home. TAC7-class devices are not portable. Specular, iridescent and velvet materials will need manual shader work, especially as colormass reports Vizoo does no BRDF fitting.

### Gaps
- No prices were found for the Browzwear FAB, the CLO Fabric Kit hardware, the Style3D Fabric Analyzer or buying a current xTex scanner.
- The Style3D fabric analyzer's specs, and any vendor feature that estimates physics from composition, are unverified.
- No accuracy benchmark compares composition- or drape-based estimates with measured parameters for luxury fabrics.
- Which tools import AxF (CLO, Browzwear, Style3D) was not verified this session. Background: CLO and Browzwear are believed to support AxF.

## 4. AI sewing-pattern recovery and image-to-3D-garment models (research and commercial): accuracy and production readiness as of 2026

### Takeaway
Research has moved fast:
- NeuralTailor (point cloud to pattern) and Sewformer;
- GarmentCode/GarmentCodeData (115k synthetic designs) and DressCode;
- LLM/VLM models AIpparel, ChatGarment and Design2GarmentCode (2025);
- a wave of 2026 preprints (Image2Garment, NGL-Prompter, PatternGSL, ReWeaver, SwiftTailor, GarmentWeaver, SewFusion, DressAgent) aimed at simulation-ready, multi-layer outputs.

But the benchmarks are mostly synthetic and measure topology (panel/edge/stitch accuracy, simulation success), not fit or faithfulness to the specific garment. Independent comparisons also conflict. Commercial image-to-pattern tools are still narrow. Style3D's AI Garment covers "supported categories" and needs pattern-maker review. Marvelous Designer's AI Pattern Drafter is a T-shirt-only beta. As of late 2026 these tools speed up a first draft for a 3D garment artist; they do not generate couture twins automatically.

### Cited Findings
**Datasets and foundations**
- GarmentCodeData (ETH Zurich and TU Dortmund) has 115,000 synthetic design samples. Each is draped on a random body shape and comes with a ground-truth sewing pattern and a 3D mesh. The authors went synthetic because real garment-pattern pairs are scarce and blocked by copyright and paywalls. NeuralTailor's earlier dataset of 23,500 designs "lacks in complexity" and does not vary body shape — [arXiv 2405.17609](https://arxiv.org/html/2405.17609v3); [ETH Research Collection](https://www.research-collection.ethz.ch/entities/researchdata/d9df8fe3-2add-49a2-bb58-21750ca7970c).
- NeuralTailor is "a pioneering work" on learning-based recovery of structured sewing patterns from 3D point clouds. DressCode is "the first text-driven garment generation pipeline that produces high-quality sewing patterns and physically-based textures" — [ReWeaver, arXiv 2601.16672](https://arxiv.org/html/2601.16672v2).
- A later paper introduces GarmentCode-XL / GarmentCodeData-XL, "the first multi-layer sewing pattern dataset with over 15K outfits" — [arXiv 2610.15582](https://arxiv.org/pdf/2610.15582) (attribution per search summary).

**Accuracy, self-reported and as reported by other papers**
- AIpparel (arXiv Dec 2024): the authors report patterns better aligned with input images than SewFormer, scoring 59.0 image-to-pattern accuracy with Panel L2 of 6.1 on their own evaluation — [arXiv 2412.03937](https://arxiv.org/pdf/2412.03937); [ETH IGL PDF](https://igl.ethz.ch/projects/aipparel/aipparel_paper.pdf).
- ChatGarment (arXiv Dec 2024) reports beating earlier methods, including SewFormer, on in-the-wild image reconstruction, with a 0% stitching failure rate — [alphaXiv overview](https://www.alphaxiv.org/overview/2412.17811).
- GarmentWeaver (arXiv Aug 2026) puts AIpparel at 91.3% panel-count accuracy and 86.53% edge accuracy, against 98.4% and 89.03% for ChatGarment. Simulation success was 73.9% for AIpparel and 97.9% for ChatGarment. The authors say ChatGarment's geometric accuracy still trails their own method — [arXiv 2608.30550](https://arxiv.org/html/2608.30550).
- SwiftTailor (arXiv Mar 2026) reports AIpparel at about 89.9% panel accuracy and 75.8% edge accuracy, with ChatGarment "far lower" in the same table — [arXiv 2603.19053](https://arxiv.org/pdf/2603.19053). This contradicts [GarmentWeaver](https://arxiv.org/html/2608.30550).
- SewFusion (arXiv Sept 2026) reports gains over AIpparel of about 6 points in panel accuracy and 8.7 points in stitch accuracy — [arXiv 2609.23548](https://arxiv.org/pdf/2609.23548).
- ReWeaver describes SewFormer's initial patterns as having "low geometric accuracy, sometimes with incorrect topology" — [arXiv 2601.16672](https://arxiv.org/html/2601.16672).

**2026 single-image, simulation-ready preprints**
- Image2Garment (Jan 2026) predicts garment geometry plus fabric descriptors, maps those to material parameters, and builds on ChatGarment — [arXiv 2601.09658](https://arxiv.org/html/2601.09658v1).
- NGL-Prompter (Feb 2026) estimates GarmentCode sewing patterns from one image of a dressed person without training, handling multi-layer outfits under occlusion through structured prompting — [arXiv 2602.20700](https://arxiv.org/html/2602.20700v1).
- PatternGSL (June 2026) is template-free: a VLM predicts a structured pattern specification, trained on 300K samples, which is then decoded deterministically into sewing patterns for simulation — [arXiv 2606.24564](https://arxiv.org/abs/2606.24564).
- DressAgent, "Inverse Garment Design with Visual Agents" (Oct 2026), is a hierarchical agentic system that recovers multi-layer outfits from one in-the-wild image, with closed-loop refinement grounded in physical simulation — [arXiv 2610.15582](https://arxiv.org/abs/2610.15582).
- Garment3DGen (2024) does 3D garment stylization and texture generation — [arXiv 2403.18816](https://arxiv.org/pdf/2403.18816).

**Commercial tools**
- Style3D Studio's "AI Garment" generates 2D pattern pieces and a 3D garment from text or a front-view image (JPG/PNG up to 50 MB) for supported categories. Style3D says the output needs review by a designer or pattern maker before sampling. "Style3D AI" is a separate web tool for images (concepts, try-on photos, prints) and does not produce patterns — [Style3D: AI pattern generation](https://www.style3d.com/blog/what-is-ai-pattern-generation-for-fashion-design/); [Style3D: generative garment design](https://www.style3d.com/blog/ai-in-fashion-style3d-revolutionizes-generative-garment-design/).
- Marvelous Designer 2025.1 (Aug 2025) added a Pattern Drafter that works from measurements, plus a beta "AI Pattern Drafter" that works from text prompts or schematic sketches. The beta is limited to T-shirts and MD's default avatars — [CG Channel](https://www.cgchannel.com/2025/08/clo-virtual-fashion-releases-marvelous-designer-2025-1/); [MD support](https://support.marvelousdesigner.com/hc/en-us/articles/48920347302297-Pattern-Drafter-Beta); [Digital Production](https://digitalproduction.com/2025/08/21/marvelous-designer-2025-1-draw-wash-repeat/). MD 2024.1's AI features were for graphics and textures — [CGPress](https://cgpress.org/archives/marvelous-designer-2024-1-introduces-new-ai-features.html). Coverage of MD 2026.1 does not mention changes to pattern generation — [Textalks](https://textalks.com/clo-virtual-fashion-has-released-marvelous-designer-2026-1/).
- A competitor's blog claims CLO3D's AI Pattern Drafter was upgraded in 2026.0. This is unverified competitor marketing — [FashionINSTA.AI blog](https://fashioninsta.ai/blog/better-than-fashioninsta-ai-for-ai-pattern-creation-alternatives-comparison-analysis).
- Pictofit claims about 3 minutes per item to capture virtual garments (vendor claim) — [TU Graz](https://www.tugraz.at/fakultaeten/csbme/start-ups/reactive-reality).
- VNTANA calls itself "the product content orchestration platform for fashion and footwear brands." It connects to CLO and Browzwear and works as a distribution and optimization layer, not a capture tool — [VNTANA](https://www.vntana.com/industries/fashion/). Threedium reports an 18% cut in concept-design cost from pilots of its AI 3D suite (sponsored piece) — [The Interline](https://www.theinterline.com/?p=37199).

### Inferences
- The training data are parametric template families: shirts, skirts, dresses, trousers, jackets. So these models will mishandle couture construction: bias-cut draping, asymmetric gathers, multi-layer tulle, corsetry, tailoring canvas and embellishment. Expect a plausible pattern from the nearest template family, which a 3D artist then corrects.
- The most useful production chain in 2026 is likely: photos (front, back, sides, details) plus flat measurements → an AI draft pattern (ChatGarment/AIpparel-class research code or Style3D AI Garment) → an artist correcting panels, seams and fit in CLO or Style3D → fabric presets (Q3). This could cut artist time on simple items (shirts, knit tops, trousers) but probably adds little for couture.
- Reported simulation success rates of about 74–98% on synthetic benchmarks only show whether a pattern stitches and drapes without failing. No benchmark found tests whether the result faithfully reproduces a specific real luxury garment.

### Gaps
- None of the retrieved results covered Design2GarmentCode.
- No independent, real-garment benchmark of the commercial tools (Style3D AI Garment, CLO AI features, Pictofit) was found.
- The conference venues of AIpparel and ChatGarment (believed to be CVPR 2025) were not verified this session.
- CLO's own 2026 AI features for its main product were not verified.

## 5. Throughput, labor and cost per item for each tier (photo catalogue, 3D visual asset, simulation-ready twin)

### Takeaway
- **Published prices:** ghost-mannequin or e-commerce photography costs about $20–$150 per product in studios, or $0.25–$25 per image for editing alone. Vendor sources put 3D garment assets mostly at about $150–$800 per SKU, ranging from $39 (offshore CLO work) to $5,000+ ("enterprise" digital twins). CLO/Marvelous freelancers bill about $25–$60/h as individuals and $120–$250/h as agencies.
- **Time per item:** reliable benchmarks are scarce and come from vendors. Pictofit claims about 3 min per garment capture, Vizoo xTex 1–2 min per material, and Artec Micro jewelry scanning 1–2 h per piece.
- **Team capacity:** the per-day figures below are analyst estimates.

### Cited Findings
**Photography (tier a)**
- A full studio ghost-mannequin service (mannequin, shoot and editing) costs about $50–$150 per product, and some studios bill about $129/h. An AI-alternative vendor puts traditional studio work at $150–$300 per SKU — [WearView FAQ](https://www.wearview.co/faq/how-much-does-ghost-mannequin-photography-cost); [Rewarx](https://www.rewarx.com/blogs/ai-ghost-mannequin-vs-traditional-photoshoot-cost-comparison) (grouped).
- Studio quotes per item:
  - $40 per image for 10 items or fewer, $35 for 11 or more.
  - $20–$35 for simple garments and $35–$50 for complex ones, plus a $100–$300 setup fee.
  - Setup fees of $70–$200 per session.
  - A UK studio charging £30 + VAT per garment for model shots, with a 5-item minimum.

  Sources: [Squareshot](https://www.squareshot.com/ghost-mannequin-photography); [soona](https://soona.co/pro-services/ghost-mannequin); [Hammonds Studio](https://www.onlinepictureproof.com/hammondsstudio/garment--ghost-mannequin-photography/978983); [Acquire Convert](https://acquireconvert.com/fashion-photography/ghost-mannequin-service/); [imagine.art guide](https://www.imagine.art/blogs/ghost-mannequin-photography-guide) (grouped; exact page per figure unconfirmed).
- A Polish studio charges €20 net per ghost-mannequin photo — [Marszał Studio](https://marszalstudio.pl/en/ghost-mannequin-photography/).
- Outsourced editing alone runs about $5–$25 per image. Entry plans start at $1.45; one service charges $0.89 for simple and $1.79 for complex images; another starts at $0.25 per image — [Pixelz](https://www.pixelz.com/sem/ghost-mannequin-services/); [Clipping Expert Asia](https://clippingexpertasia.com/?p=64281); [Path Edits](https://pathedits.com/pages/ghost-mannequin) (grouped).
- The traditional ghost mannequin needs two photographs and one composite with matched lighting — [Photoroom guide](https://photoroom.com/blog/ghost-mannequin-photography); [Evoto tutorial](https://blog.evoto.ai/ghost-mannequin-photography-tutorial/) (grouped).
- Automation speeds up throughput, but "human review is mandatory... especially on lacy or irregular garments" — [Retouching Labs](https://retouchinglabs.com/?p=67616) (grouped).

**3D assets (tiers b and c)**
- 3D asset prices from vendor and merchant sources (grouped; all vendor-authored):
  - custom 3D garment or digital sample from $39 per garment, and fabric digitalization from $15 per material;
  - enterprise digital-twin work at $500–$5,000+ per garment;
  - virtual-try-on asset creation at $50–$500+ per garment;
  - photogrammetry at $150–$500 per SKU;
  - manual modelling by an artist at $200–$800 per SKU;
  - simulation software at $50–$500/month depending on license tier.

  Sources: [BinaryCloth 2026 guide](https://binarycloth.com/what-is-3d-fashion-design/); [Adstronaut 2026](https://www.adstronaut.net/blog/what-is-digital-sampling-fashion); [Antla](https://antla.io/blog/virtual-try-on-software-cost); [WEARFITS](https://wearfits.com/articles/cost-efficient-3d-modeling-returns).
- One vendor claims automated generation at €0.008–€0.03 per asset. It is unclear what "asset" means, and the vendor has an interest in the claim — same grouped sources as above.
- Generic (non-fashion) product digital twins cost about $500–$1,500 for simple products and $3,000–$5,000 for complex ones — [Twikit](https://twikit.com/what-are-the-costs-of-a-digital-twin-for-your-product-catalog/); [Framesixty](https://framesixty.com/digital-twin-product-development/) (grouped).
- CLO 3D labor rates:
  - an Upwork agency at $120–$250/h;
  - individual Upwork profiles at $25/h and $55/h;
  - a freelance CLO 3D artist role at $40–$60 with a 20 h/week minimum;
  - a quote of $200–$300 per model "depending on the complexity";
  - Fiverr CLO gigs at "up to $50" with 2–5-day delivery.

  Sources: [Upwork agency](https://www.upwork.com/agencies/2001115320380101619/); [Upwork fashion designers](https://www.upwork.com/hire/fashion-designers/it/); [Teal job post](https://www.tealhq.com/job/clo-3d-artist_7ea1a7bf0990ef53a5849a39aa7cf0421d2d6); [Freelancehunt](https://freelancehunt.com/en/project/clothing-line-design/1562647.html); [Fiverr example](https://fiverr.com/nothingtowear/create-3d-garment-design-in-clo3d) (grouped).
- Capture-time anchors:
  - Pictofit, about 3 min per garment (vendor) — [TU Graz](https://www.tugraz.at/fakultaeten/csbme/start-ups/reactive-reality).
  - Vizoo xTex, 1–2 min per material — [Texprocess listing](https://texprocess.messefrankfurt.com/frankfurt/en/exhibitor-search.detail.html/vizoo-gmbh/mf_1_0051898234_3648512_10000009202401.html).
  - Artec Micro service, a full jewelry piece "in just 1-2 hours, half the time it would take to CAD model them" (vendor) — [Artec Cooksongold case](https://www.artec3d.com/cases/cooksongold-jewelry); [The Manufacturer](https://www.themanufacturer.com/articles/cooksongold-accelerates-bespoke-jewellery-design-with-artec-3ds-micro-3d-scanner/) (grouped).
- Equipment price anchors: Artec Eva $19,800, Leo $29,800–$38,300 (see Q1). TAC7 is reportedly about €150k (hearsay, see Q3).
- Rework burden: 3D teams can spend "up to 70% of their time reworking existing assets for different uses" — [The Interline](https://www.theinterline.com/?p=30447); [Interline DPC Report 2024 excerpt](https://ualresearchonline.arts.ac.uk/id/eprint/23158/7/Pages%20from%20The-Interline-DPC-Report-2024_compressed.pdf) (attribution per search summary).

### Inferences
All figures in this section are analyst estimates; no published time-and-motion benchmarks were found.

**Tier (a): Photographic catalogue**
- **Output:** 4–8 views per item (front, back, side, detail, labels), AI background removal or ghost-mannequin composite, attributes and label OCR.
- **On-site time per item:** garments 4–8 min (dress the form, shoot, re-hang); shoes and bags 3–5 min on a turntable; jewelry and watches 5–10 min with polarized lighting.
- **Off-site time per item:** 2–10 min of AI-assisted retouching and QA.
- **Items per day on site:** about 60–120 for a 3-person team with one station; about 120–200 for 4 people with two stations.
- **Cost basis per item:** studio market rates are $20–$150, and editing alone $0.25–$25 per image. An in-home premium service is likely $40–$150 including travel and white-glove handling.
- **Key equipment:**
  - full-frame camera, tethering laptop and colour chart;
  - portable strobes or LEDs with softboxes, and a collapsible sweep or light tent;
  - adjustable ghost-mannequin forms (men's and women's, several sizes);
  - steamer, turntable and polarizing filters.
- **Key skills:** fashion product photographer; stylist/dresser trained in couture handling; cataloguer/archivist.

**Tier (b): 3D visual asset**
- **Output:** a static textured mesh or splat. Garments come out as a garment on a form; rigid accessories are fully usable.
- **On-site time per item:** 8–20 min (turntable photogrammetry with 60–200 photos, or a handheld scan for shoes and bags).
- **Off-site time per item:** 0.5–3 h of cleanup, retopology and PBR work for garments; 2–8 h for jewelry and watches, or a CAD remodel.
- **Items per day on site:** about 20–50.
- **Cost basis per item:** $150–$500 (the vendor photogrammetry range); jewelry and watches cost more.
- **Key equipment:** the tier (a) kit plus a motorized turntable, a single- or multi-camera rig, a handheld structured-light scanner for shoes and bags (Artec Leo about $30–38k) and a GPU workstation.
- **Key skills:** photogrammetry/scanning technician; 3D generalist for retopology and PBR texturing.

**Tier (c): Simulation-ready twin**
- **Output:** pattern pieces, seams, fabric physics and PBR materials, drapable on the client's avatar and animatable.
- **On-site time per item:** 20–45 min for flat measurements, construction photos, care-label OCR, weighing, an appearance scan of a flat area, and a hang/drape video.
- **Off-site time per item, in 3D garment artist time:**
  - simple garments, about 4–8 h;
  - tailored jackets and coats, about 1–3 days;
  - couture gowns and embellished pieces, about 3–10 days.
- **Items per day on site:** about 10–20 captured. The artist backlog is the bottleneck.
- **Cost basis per item:** $200–$800 (the vendor "manual modelling" range) up to $500–$5,000+ (enterprise). At $40–$120/h for 8–80 h, that is about $320–$9,600.
- **Key equipment:** the tier (b) kit plus a Vizoo-class appearance scanner, a scale, and CLO/Browzwear/Style3D seats at $50–$500/month.
- **Key skills:** a 3D garment artist at pattern-maker level (CLO/MD); a material artist; QA against reference photos.

**Wardrobe-level arithmetic (estimate)**
- **Tier (a), whole wardrobe:** a 1,500-item wardrobe at about 100 items/day takes about 15 team-days on site, for roughly $60k–$225k at $40–$150 per item.
- **Tier (b), accessories:** say 400 shoes, bags and jewelry pieces at about 35/day, which is about 12 team-days and roughly $60k–$200k.
- **Tier (c), every garment:** this is impractical. 1,000 garments × 0.5–3 artist-days comes to about 500–3,000 artist-days (about 2–12 artist-years), or roughly $0.5M–$3M+.

**Sensible offer: triage**
- Tier (a) for everything.
- Tier (b) for rigid accessories and hero garments.
- Tier (c) for a curated "capsule" of roughly 20–100 favourite garments.
- Brand-supplied twins where they exist (Q9).

**Labor mix**
- The on-site crew of 2–4 people:
  - a lead photographer/scan technician;
  - a wardrobe handler/stylist trained in couture handling (gloves, steaming, padding the form);
  - a cataloguer/data specialist covering RFID tagging, label OCR, attribute QA and inventory reconciliation.
- Pattern-making 3D artists work off-site, possibly offshore at the lower rates. Client confidentiality may limit offshoring.

### Gaps
- No credible published minutes-per-item or items-per-day figures were found for ghost-mannequin, flat-lay or 3D-scanning studios. The per-day numbers above are estimates.
- No published hours-per-garment benchmarks were found for building CLO/Browzwear twins of existing garments, broken down by complexity.
- No pricing was found for on-location (in-home) digitization services specifically.

## 6. Hard cases: sequins/beading, sheer/lace, satin/specular, velvet, fur/feathers, black fabrics, knitwear, leather, shoes, bags, jewelry, watches

### Takeaway
**Capture:** specular, translucent, black and finely structured materials defeat passive optical reconstruction and structured light. Photogrammetry copes better, but not consistently. Jewelry and watches need controlled, polarized studio lighting or a CAD remodel, because metal glares and gems refract.

**Simulation and rendering:** CLO has workarounds:
- Fur Strand (beta, CLO 2025.0), with fox, mink, angora and sherpa presets;
- sequins as topstitch textures or OBJ trims;
- adjustable trim weight.

Lace, feathers and novelty yarns can't be measured with standard physics testers. A hand-built look-alike is achievable; exactly reproducing one specific embellished couture piece takes a lot of labor.

### Cited Findings
- A patent says it may be "impossible to digitise a garment with reflective sequins or translucent material with a passive optical sensor" — [US patent 10636206](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10636206). Contradicted by Queenly's Polycam results on sequined and transparent formal dresses — [Queenly Engineering](https://medium.com/queenly-engineering/high-resolution-3d-models-of-formal-dresses-using-lidar-and-photogrammetry-efe559041041).
- Black, shiny and transparent surfaces are hard for the Artec Leo and Eva without preparation such as contrast spray — [All3DP](https://all3dp.com/1/artec-leo-review-3d-scanner-specs-price/); [3DNatives](https://www.3dnatives.com/en/3dnatives-lab-testing-the-artec-leo-3d-scanner-150320214/); [3DPrint.com](https://3dprint.com/276105/home-review-of-the-artec-eva-3d-scanner-and-artec-studio-15-software/).
- CLO Fur Strand (new in CLO 2025.0, beta):
  - shows individual strands in the 3D window;
  - has presets for fox, mink, angora and sherpa;
  - offers cylinder, plane or line strand shapes;
  - can be previewed in Default, Quality and Interactive render.

  The older fur material is render-only (Interactive Render). Fur "requires a lot of computer resources," so CLO advises using it only on the pieces that need it — [CLO: Create Fur Strand (Beta)](https://support.clo3d.com/hc/en-us/articles/44205065227801-Create-Fur-Strand-Beta).
- CLO sequins can be done two ways, per a 2020 guide (dated) — [CLO Trims guide (Scribd copy)](https://www.scribd.com/document/516392826/Guide-Trims-A-Basic-Guide); [CLO support attachment](https://support.clo3d.com/hc/en-us/article_attachments/360083874053) (grouped):
  - as a topstitch texture on internal lines, with extra brushing effects for shine;
  - as "buttons": a flat pattern with low particle distance and added thickness, exported as OBJ.

  Beads are imported as OBJ trims with a texture, per the same guide.
- Iridescent sequin shimmer depends on custom normal orientation — [CLO community](https://support.clo3d.com/hc/ja/community/posts/900002346366-Replicating-iridescent-sequins). Heavy trims pull garments down, but trim weight can be adjusted — [CLO community](https://support.clo3d.com/hc/ja/community/posts/900002144406-Weight-of-the-trims-pulls-the-garment-down).
- Physical testing limits: feather yarns, novelty yarns and loose openwork lace are hard to measure for stretch and bending — [CLO support](https://support.clo3d.com/hc/en-us/articles/40040576374425).
- Knit and fuzzy garments: Pixar published "Hypertextural Garments on Pixar's Soul" on highly textured cloth in film; the URL slug "CurveCloth" suggests a curve-based method — [Pixar paper](https://graphics.pixar.com/library/CurveCloth/paper.pdf).
- Jewelry, per [Aniwaa jewelry scanners guide](https://www.aniwaa.com/buyers-guide/3d-scanners/jewelry-3d-scanners/):
  - Reflective metals return light unstably, causing glare, noise and lost tracking.
  - Gemstones transmit, refract and absorb light, which undermines surface reconstruction.
  - Jewelry scanners usually use blue structured light and export to jewelry CAD.
  - Preparing the piece, for example with a matte coating, is common.
- Photogrammetry of metal artefacts: reflection points cause reconstruction errors, so a carefully designed photographic setup is needed — [ISPRS Archives 2022](https://isprs-archives.copernicus.org/articles/XLVIII-2-W1-2022/121/2022/isprs-archives-XLVIII-2-W1-2022-121-2022.pdf).
- A scan "good enough for visual reference may still be poor for scan-to-CAD" — [Aniwaa](https://www.aniwaa.com/buyers-guide/3d-scanners/jewelry-3d-scanners/); [Artec Cooksongold case](https://www.artec3d.com/cases/cooksongold-jewelry) (grouped).
- Watches: a rendering firm describes Baresi & Caine, which had modelled its Stella Luce watch in-house in KeyShot but could not reach the photorealism it wanted — [XO3D](https://xo3d.co.uk/resources/3d-rendering/jewellery-rendering/).
- Shoes and bags: Tapestry's Digital Product Creation team uses Substance 3D, and calls its Jelly Tabby bag "a perfect case study in both time and cost savings" — [Adobe blog, Oct 2025](https://blog.adobe.com/en/publish/2025/10/03/how-tapestry-scaling-fashion-design-digital-twins-substance-3d).

### Inferences
Hard-case summary (analyst judgement):

- **Sequins/beading**
  - *Difficulty:* High (specular sparkle, fine geometry).
  - *Best approach:* high-resolution photos under several light angles; sequin texture maps or instanced trims in CLO; artist look-dev.
  - *Achievable quality:* convincing at mirror viewing distance; individual sequins not accurate.
- **Sheer/lace/tulle**
  - *Difficulty:* High (translucency, holes, layers).
  - *Best approach:* photograph on a contrasting backing to build opacity/alpha maps; CLO opacity plus presets (lace is hard to measure physically).
  - *Achievable quality:* opacity pattern good; drape approximate.
- **Satin/charmeuse**
  - *Difficulty:* Medium-high (specular; structured light fails).
  - *Best approach:* cross-polarized photogrammetry for base colour, plus shader tuning; appearance-scan a flat area if possible.
  - *Achievable quality:* good; anisotropic highlights need an artist.
- **Velvet**
  - *Difficulty:* Medium-high (sheen changes with viewing angle).
  - *Best approach:* multi-angle appearance capture and a sheen shader.
  - *Achievable quality:* plausible, unverified (no source found).
- **Fur/feathers**
  - *Difficulty:* Very high (no clean surface).
  - *Best approach:* hand-tuned CLO Fur Strand presets; feathers as modelled trims.
  - *Achievable quality:* stylized to good; heavy render cost.
- **Black fabrics**
  - *Difficulty:* High (low signal for scanners, crushed shadows).
  - *Best approach:* careful exposure with raking light to show texture.
  - *Achievable quality:* good with skilled photography.
- **Knitwear**
  - *Difficulty:* Medium (stretchy, changes shape).
  - *Best approach:* pattern plus knit texture and normal maps; high-stretch presets.
  - *Achievable quality:* good at a distance; stitch-level realism is costly.
- **Leather**
  - *Difficulty:* Low-medium if matte; patent leather is a specular case.
  - *Best approach:* structured light or photogrammetry.
  - *Achievable quality:* very good.
- **Shoes/structured bags**
  - *Difficulty:* Low-medium (rigid).
  - *Best approach:* turntable photogrammetry or a handheld scan; a rigid asset plus strap simulation; brand CAD may exist.
  - *Achievable quality:* very good.
- **Jewelry**
  - *Difficulty:* Very high (metal glare, gem refraction, and client pieces can't be sprayed).
  - *Best approach:* macro photography plus a CAD remodel, or brand CAD; gem shaders.
  - *Achievable quality:* excellent visually if remodelled, at high labor cost.
- **Watches**
  - *Difficulty:* Very high (polished metal, crystal, fine dial detail).
  - *Best approach:* brand CAD or a specialist remodel; photogrammetry only as reference.
  - *Achievable quality:* excellent if remodelled; substantial effort per piece.

### Gaps
- No source specifically tested capturing fur, feathers or velvet.
- No quantitative quality metrics were found for any hard-case category.
- No cost per jewelry or watch 3D model was found; the only figure is Artec's claim of 1–2 h capture.
- The current (2026) CLO workflows for sequins and beads were not confirmed; the details above come from a 2020 guide.

## 7. Auto-cataloguing AI: garment attribute recognition, brand/label OCR, matching to retail catalogues, background removal

### Takeaway
Recognising the broad category and removing backgrounds are mature and cheap. Fine-grained attributes (fabric, pattern, neckline, embellishment) are still error-prone and need human review, though vision-language models now make zero-shot labelling practical. Visual search over large retail indexes works, using CLIP, FashionCLIP, Fashion SigLIP or DINOv2 embeddings, in systems of about 12M products. No accuracy figures were found for brand/label OCR or for matching luxury and archival pieces to exact SKUs.

### Cited Findings
- A study of a production retail catalogue found product-type classifiers outperform attribute classifiers, and transfer learning improved accuracy by only 1–2 points. The source is an older, 2018-era ECCV workshop volume — [Springer chapter](https://rd.springer.com/chapter/10.1007/978-3-030-11015-4_1).
- A 2026 workshop paper on zero-shot product attribute labelling with VLMs says fine-grained attributes ("necklines, waist accessories, fabrics, and patterns") require "both visual perception and domain knowledge." It proposes a three-tier evaluation that separates visibility-detection errors from classification errors — [arXiv 2601.15711](https://arxiv.org/html/2601.15711).
- An Amazon paper describes a scalable framework that uses VLMs to extract visual attributes automatically in e-commerce, validated by human annotators — [arXiv 2507.09950](https://web3.arxiv.org/pdf/2507.09950) (attribution per search summary).
- LookSync is a large-scale visual product search system indexing about 12 million products from multiple retailers. It was tested with CLIP, FashionCLIP, Fashion SigLIP and DINOv2 embeddings — [arXiv 2511.00072](https://arxiv.org/pdf/2511.00072). An earlier system: SK Planet visual fashion-product search (2016, dated) — [arXiv 1609.07859](https://arxiv.org/pdf/1609.07859).
- AI ghost mannequin and background removal: autoRetouch launched a "Ghost Mannequin" AI for clothing photography — [SLR Lounge](https://www.slrlounge.com/autoretouch-debuts-ghost-mannequin-ai-promises-to-streamline-clothing-photography/). Vendors claim one flat-lay or hanger photo in and a finished result "in under a minute." They concede that for premium or luxury products, traditional photography "may still provide the highest level of realism" — [Rewarx](https://www.rewarx.com/blogs/turn-flat-lay-clothing-photos-into-ghost-mannequin-ai). Photoroom and CapCut/Dreamina also offer AI conversion from flat-lay to ghost-mannequin or on-model images — [Photoroom](https://www.photoroom.com/blog/how-to-turn-flat-lay-photos-into-on-model-images); [Dreamina](https://dreamina.capcut.com/ai-image/ghost-mannequin-from-flat-lay).
- Automated retouching "accelerates throughput but human review is mandatory... especially on lacy or irregular garments" — [Retouching Labs](https://retouchinglabs.com/?p=67616) (grouped).

### Inferences
- For a private wardrobe the strongest identification signal is the labels, not the garment image. Photographing the brand label, care label and any style or serial tags lets a VLM + OCR pipeline read brand, size, composition (which feeds the physics presets in Q3), origin and sometimes style or season codes. Visual search against brand e-commerce and resale archives can then propose a match for a human to confirm.
- Expect heavy automation for category, colour and basic pattern. Fabric, embellishment, era or season, and exact model name will need human QA, especially for vintage, couture and bespoke items that never appeared in a retail catalogue.

### Gaps
- No accuracy data was found on brand-label OCR or exact-match rates for luxury items, and no evaluation on vintage or couture pieces.
- No top-1/top-5 benchmark numbers were retrieved for FashionCLIP or SigLIP on fine-grained attributes.

## 8. Item tracking: washable RFID/NFC garment tags and smart-closet readers across multiple residences

### Takeaway
Laundry-grade UHF RFID is mature in industrial linen and uniform rental. HID LinTRAK is rated for 200 commercial wash cycles, and Xerafy TEX TRAK withstands 90 °C washing with about a 5 m read range on fixed readers. Discreet fashion-grade options exist: Fujitsu WT-A533L, a "virtually invisible" fashion tag, and Primo1D E-Lix, a thread tag for clothing, shoes and leather goods. Tags cost roughly $0.5–$1.5 each. Consumer "smart closet" readers appear only in patents. A service would install commercial fixed UHF readers and antennas in dressing rooms and use handheld readers for audits.

### Cited Findings
- HID LinTRAK C15S-MRI-M850 is rated for 200 commercial wash cycles or 100 sterilization cycles — [Atlas RFID](https://www.atlasrfidstore.com/hid-lintrak-c15s-mri-m850-uhf-rfid-laundry-tag/). HID says its laundry tags resist "over 200 wash cycles" — [HID textile RFID tags](https://www.hidglobal.com/solutions/textile-rfid-tags). Some HID LinTag 200 and C15-MRI listings are marked end-of-life, with prices on quote — [Atlas RFID LinTag 200](https://www.atlasrfidstore.com/hid-global-lintag-200-uhf-rfid-laundry-tag-monza-5).
- The 200-cycle ratings come from controlled lab tests (typically a 75 °C wash, moderate spin, line drying), so field life may differ. In a worked example, a $1.50 tag rated for 200 washes costs about $0.0075 per use — [Syntek procurement guide](https://www.syntekrfid.com/info/rfid-laundry-tags-for-linen-management-a-proc-103512744.html).
- Xerafy TEX TRAK UHF laundry tag (50 × 12 mm, NXP UCODE 9xe): withstands 90 °C washing and reads up to 5 m with fixed readers — [Atlas RFID](https://www.atlasrfidstore.com/xerafy-tex-trak-uhf-rfid-laundry-tag-50-mm-x-12-mm-nxp-ucode-9xe/).
- Datamars prices tags by volume and by whether readers are bought too. A non-laundry Datamars tag sells for $0.55–$0.70 depending on volume — [RFID Journal](https://www.rfidjournal.com/question/where-can-i-find-tags-for-use-on-textiles).
- Fujitsu WT-A533L UHF fashion tag: "virtually invisible, flexible and ideal for fashion designer retail and rental tracking." Washability is not clearly stated — [Atlas RFID](https://www.atlasrfidstore.com/fujitsu-wt-a533l-uhf-rfid-fashion-tag-6-900-tags-clearance).
- Murata lists E-Lix, a thread-type RFID tag made and sold by Primo1D (France) and aimed at clothing, shoes and leather goods — [Murata](https://www.murata.com/en-us/products/rfid/rfid/overview/lineup/uhf/clothing).
- Not all laundry tags are UHF: Smartrac (Avery Dennison) Maxdura is a thin HF laundry tag — [Avery Dennison](https://rfid.averydennison.com/en/home/news-insights/insights/industrial-applications-smartrac-offers-new-cost-effective-laundry-tag.html).
- Research: a 2020 Sensors paper validated a UHF tag through textile wash cycles, and notes "less research on the development of UHF RFID tags for wearable and washable textiles" — [MDPI Sensors 2020](https://www.mdpi.com/1424-8220/20/12/3451); [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7349887).
- Tag lifespan depends on washing conditions, detergents and where the tag sits in the garment (vendor caveat) — [Atlas RFID laundry tags](https://www.atlasrfidstore.com/rfid-laundry-tags/) (grouped).
- Smart closets and dry cleaning, patents only:
  - an RFID apparel tag built to survive "industrial processing and post care treatment," including dry cleaning — [US 9064197](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9064197);
  - "garment tags for intelligent laundering alerts" that store care data, some using BLE — [US 9928722](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9928722);
  - a clothes-treating apparatus with an RFID reader that can work "as a kind of a closet" — [US 7971777](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7971777).

  No commercial consumer smart-closet product turned up.

### Inferences
- **Architecture across residences:**
  - One UHF tag per item, sewn into a seam, care label or discreet pocket, or a thread tag for delicate pieces.
  - Fixed UHF readers with ceiling or shelf antennas in each dressing room and luggage area.
  - Handheld readers for audits and staff.
  - Everything synced to the wardrobe catalogue, giving status such as "last seen at Residence X / closet Y / out at dry cleaner."
- **UHF vs NFC:** UHF's metre-scale read range suits presence at room level. NFC, at centimetre range, suits tap-to-identify by staff or from the client's phone. Brand DPP programmes (Q9) may already put NFC chips into some luxury goods, but this is unverified for specific brands.
- **Risks:**
  - Vendor ratings cover industrial laundry, not perchloroethylene or hydrocarbon dry cleaning, steam pressing or hand-washing of delicates, so these need testing.
  - Couture clients may object to sewn-in hardware. Offer hang-tags or removable tags for items that are only stored, and sewn tags for items that are laundered often.
  - Metal-rich items (jewelry, watches) detune UHF and need on-metal tags or tagging of the storage tray.

### Gaps
- No data on laundry-tag survival under dry cleaning (perc or hydrocarbon) was found.
- No commercial residential smart-closet RFID products or installers were found.
- No NFC-specific consumer wardrobe tag data was found.

## 9. Supply of digital twins from brands: 3D design adoption, EU ESPR Digital Product Passport timeline, Aura Blockchain Consortium

### Takeaway
3D design is mainstream at premium and mass-market brands:
- Hugo Boss reported 64% of design done digitally, with a 90% goal for 2023.
- Tommy Hilfiger targeted 100% 3D apparel design from Spring 2022.
- Tapestry runs 3D digital product creation for bags.

Luxury houses adopted later and unevenly, and no evidence was found of brands giving customers simulation-ready CLO or VStitcher files.

The EU textile DPP is not law yet. The delegated act is indicatively due in Q4 2027, followed by a transition of at least 18 months, so mandatory passports start mid-2029 at the earliest. The content rules are not final, and no 3D requirement was found.

The Aura Blockchain Consortium already issues item-level passports focused on authenticity and provenance. Its members include Louis Vuitton, Prada, Dior, Cartier and Bulgari, and it has recorded 40–50M+ products. That makes it a plausible future channel for brand-supplied twins, but not a source of twins today.

### Cited Findings
**3D design adoption**
- Hugo Boss:
  - Its digital design share was 64% at the time of an Adobe interview, with a goal of 90% digital design for 2023, and physical samples per collection were down more than 30% — [Adobe Substance magazine](https://www.adobe.com/products/substance3d/magazine/hugo-boss-leverages-substance-for-3d-fashion-design).
  - An earlier target was to develop 80% of collections digitally by 2022 — [Hugo Boss newsroom](https://group.hugoboss.com/en/newsroom/stories/from-sketch-to-sale-collection-development-goes-digital).
  - The Pre-Fall 2021 BOSS Menswear Casualwear collection (105 pieces) was developed digitally end to end — [Hugo Boss news](https://group.hugoboss.com/en/newsroom/news/news-detail/hugo-boss-digitalizes-collection-development-and-distribution).
  - Adobe reports 30% fewer samples and 85% faster creation-to-shelf — [Adobe case study](https://business.adobe.com/customer-success-stories/hugo-boss-case-study.html).
  - Hugo Boss partnered with Adobe in 2022, with 400+ employees using the tools — [FashionNetwork 2022](https://ww.fashionnetwork.com/news/Hugo-boss-partners-with-adobe-for-3d-design,1450489.html).

  All these figures are from 2020–2023. No current figure was found, and Hugo Boss's garment-simulation vendor was not confirmed.
- Tommy Hilfiger (PVH):
  - In 2019 it committed to 100% 3D apparel design by Spring 2022 — [FashionUnited 2019](https://fashionunited.com/news/fashion/tommy-hilfiger-commits-to-100-percent-3d-apparel-design/2019110830787).
  - The aim was to eliminate physical sketches and samples, so many products would exist only in 3D until produced or sold — [Retail Dive](https://www.retaildive.com/news/tommy-hilfiger-to-transition-design-process-to-digital/566945).
  - Its 3D programme began in 2017 through the STITCH incubator and built proprietary tools, including a digital fabric, pattern and colour asset library — [Textile World 2019](https://www.textileworld.com/textile-world/knitting-apparel/2019/11/tommy-hilfiger-commits-to-3d-design-to-realize-ambitious-digitalization-journey/).
  - A Fall 2020 capsule was planned as its first collection designed, developed and sold entirely digitally — [FashionNetwork](https://bg.fashionnetwork.com/news/Tommy-Hilfiger-takes-latest-step-toward-fully-digital-design,1156680.html).
  - Its European B2B sales process was reported as 80% digital — [CIO.com (Spanish)](https://www.cio.com/article/2073446/el-80-del-proceso-de-venta-b2b-en-europa-de-tommy-hilfiger-es-digital.html).

  Whether the 100% target was met is unconfirmed.
- Luxury:
  - "For luxury houses or design-driven brands, 3D felt too clinical and too far from the drape and texture needed." Full 3D adoption is "still very much a work-in-progress" — [Everything a but Denim (Substack)](https://everythingabutdenim.substack.com/p/not-everything-is-ai-part-2-how-clothes).
  - A paper abstract says Balenciaga, Gucci and The Fabricant use CLO (a single claim) — [ResearchGate](https://www.researchgate.net/publication/394144172_The_Role_of_CLO_3D_in_High-End_Virtual_Fashion_Design).
  - Chargeurs' digital interlinings are used in CLO, and Chargeurs' clients include Chanel, Dior, Balenciaga and Gucci. These are interlining clients, not confirmed 3D users — [Colorp](https://www.colorpglobal.com/news/digital-interlining-the-hidden-layer-of-3d-digital-fashion-design/).
  - A market report claims Browzwear leads among European luxury brands and lists LVMH and Kering as adopters (unverified boilerplate) — [Dataintelo](https://dataintelo.com/report/global-3d-fashion-design-software-market).
  - Browzwear supplied six 3D designers to recreate high-end resort wear for Vogue Scandinavia (vendor source) — [Browzwear blog](https://browzwear.com/blog/bringing-luxury-fashion-into-the-digital-world).
- PVH (Calvin Klein, Tommy Hilfiger), adidas and Under Armour have made 3D prototyping central to design (glossary-level source) — [Oui Speak Fashion](https://ouispeakfashion.com/glossary/3d-prototyping). Vendor-linked coverage says Puma, PVH, Under Armour and Walmart use Browzwear — [Lumesa 2026 roundup](https://www.lumesa.ai/post/8-best-3d-clothing-design-software-in-2026) (attribution per search summary).
- Tapestry's DPC team uses Adobe Substance 3D with a "create once, use many" approach, and lifelike digital samples reduce physical sampling — [Adobe blog, Oct 2025](https://blog.adobe.com/en/publish/2025/10/03/how-tapestry-scaling-fashion-design-digital-twins-substance-3d). BoF has covered "how virtual sampling went mainstream" (title only seen) — [BoF](https://www.businessOffashion.com/articles/technology/how-virtual-sampling-went-mainstream/).
- VNTANA connects CLO and Browzwear design files to downstream content, which shows brand-side 3D asset pipelines exist — [VNTANA](https://www.vntana.com/industries/fashion/).

**EU ESPR Digital Product Passport (textiles)**
- The European Commission's textile page gives an indicative date of Q4 2027 for adopting the ESPR textiles delegated act, subject to change — [EC textile/apparel DPP](https://single-market-economy.ec.europa.eu/single-market/digital-product-passport/textile-apparel_en). Its main DPP page gives Q3–Q4 2027 for textiles, aluminium and tyres, and says operators get a transition period of at least 18 months after each delegated act is adopted — [EC DPP](https://single-market-economy.ec.europa.eu/single-market/digital-product-passport_en).
- A clothing DPP therefore won't be mandatory before mid-2029 — [Projet Celsius](https://projetcelsius.com/en/blog/textile-digital-product-passport-date/). No textile act has been adopted, and whether passports will be item-level or lot-level is undecided — [Textile School](https://www.textileschool.com/42401/textile-digital-product-passport/); [Tappr](https://www.usetappr.com/regulation/espr-textiles/) (grouped).
- An older, more optimistic forecast (from early 2026) expected the act between late 2026 and Q2 2027, with compliance around mid-2028. That conflicts with the Commission's Q4 2027 date — [Avelero](https://www.avelero.com/updates/fashion-digital-product-passport-timeline/). A 2024 Decrypt piece expected DPP rules "around 2026 or 2027," which is now outdated — [Decrypt](https://decrypt.co/219314/entire-luxury-industry-embrace-crypto-aura-ceo).

**Aura Blockchain Consortium**
- About 40 members, including Louis Vuitton, Prada, Mercedes-Benz, Dior, Cartier and Bulgari (2024) — [Decrypt](https://decrypt.co/219314/entire-luxury-industry-embrace-crypto-aura-ceo). More than 40 million products recorded on its private blockchain — [Aura](https://auraconsortium.com/?p=2216); later reported as past 50 million — [Journal du Luxe](https://www.journalduluxe.fr/fr/business/lvmh-prada-cartier-otb-blockchain-luxe-aura). LVMH itself was not confirmed as a member, only its houses.
- Activity listed on Aura's news pages, 2025–2026 (dates per search summary, treat with some caution) — [Aura: Another Tomorrow](https://auraconsortium.com/news/another-tomorrow-joins-aura-consortium); [Aura: Axopar](https://auraconsortium.com/?p=2357):
  - Prada Re-Nylon "SEA BEYOND: a Digital Product Passport in every piece" (May 2026);
  - Bvlgari extends its Digital Passport to timepieces (Apr 2026);
  - Tiffany & Co. joins;
  - Poltrona Frau launches furniture passports (June 2026);
  - Another Tomorrow joins (Jan 2026), and Axopar joins (boats, passports from spring 2026);
  - Marcel Härtlein appointed CEO (Jan 2026) and Stefano Rosso appointed Chairman (Apr 2026).
- MCM launched its first DPP with Aura — [Aura: MCM](https://auraconsortium.com/use-cases/mcm-joins-aura-blockchain-consortium-launching-inaugural-dpp). Tod's added DPPs to its My Gommino collection — [Aura: Tod's](https://auraconsortium.com/news/tods-digital-product-passports-to-its-iconic-my-gommino-collection).
- Glossy has covered how DPPs are showing up in luxury (title only seen) — [Glossy](https://www.glossy.co/fashion/luxury/how-digital-product-passports-are-showing-up-in-luxury).

### Inferences
- **Supply exists in principle.** Many premium brands create 3D files during design, and accessories brands such as Tapestry build digital twins of bags.
- **The files need work.** They are design-stage, IP-sensitive assets built for sampling rather than consumer try-on, and often differ from final production (fabric substitutions, trims, fit changes). Even when a brand agrees to share, expect licensing negotiation, cleanup and format conversion (CLO zprj/VStitcher to the mirror runtime).
- **Passports give a hook, not a mandate.** DPP and Aura passports create a natural per-item identifier and data link, and a brand could voluntarily attach a "digital twin" URL to a passport. Nothing in the retrieved regulatory material requires 3D, and mandatory textile DPPs are roughly 2029 onward.
- **Brand-twin timing.** A model of brand-supplied twins for new purchases, with scanning for vintage, archive and bespoke items, is plausible for 2027–2030 but not something to count on in 2026.
- **Coverage gaps.** Because luxury adopted 3D late and unevenly, couture and many luxury ready-to-wear pieces may have no usable sim-ready file at all.
- **Bespoke patterns.** Bespoke tailors and couture ateliers usually keep paper or CAD patterns for clients' garments. With client authorization, these could be a better pattern source than AI recovery for tailored pieces (not evidenced in the sources).

### Gaps
- No primary-source confirmation of current 3D design adoption at LVMH houses, Kering houses, Prada or Chanel. Brand-specific searches could not run because the search budget ran out.
- No evidence was found of any brand supplying consumer-usable sim-ready twins of purchased items, or of retailers (e.g., Farfetch, Zalando, Net-a-Porter) requiring 3D assets from luxury brands.
- The textile DPP's final information requirements, including whether a 3D model could be an optional data field, are not set because the delegated act has not been adopted.
