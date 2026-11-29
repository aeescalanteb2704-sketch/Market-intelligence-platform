# Virtual Try-On of a Specific Person in Specific Digitized Garments: AI and Graphics State of the Art (late 2026)

*Method note for the report writer: these notes were researched on 2026-11-29. WebFetch could not reach arxiv.org, huggingface.co, alphaxiv.org or aimodels.fyi from this session (those hosts are not in the session's allowed network list), and the web-search budget shared by all agents ran out partway through. So every finding comes from search-engine summaries of the cited pages, not from reading the full text. Check exact numbers before quoting them as headline figures. Most 2026 research results are arXiv preprints with self-reported benchmarks. arXiv IDs encode year and month (for example, 2611.xxxxx is November 2026). Results from before 2025 are flagged as older.*

## 1. Image-based diffusion try-on (VTON) and general image models: quality, benchmarks, failure modes, commercial APIs

### Takeaway
Photoreal still images of a specific garment on a specific person are a mature, cheap commodity in 2026. Dedicated models (CatVTON, Leffa, FitDiT, IDM-VTON and their 2025–26 DiT/FLUX-based successors) cluster around FID ≈ 9 on VITON-HD and ≈ 5 on DressCode. General image-editing models such as Nano Banana Pro, GPT-Image-2 and Seedream 5 now match dedicated models, or beat them on hard garments. Commercial APIs cost about $0.06–0.075 per image. Benchmark scores hide three problems that matter for this product: quality drops sharply on less curated images (FID ≈ 41–47), standard metrics do not measure garment fidelity (logos, fine detail), and mainstream models produce a "neutral fit" that does not reflect true size. These models show what a garment looks like on the person, not whether it fits.

### Cited Findings

#### Benchmarks for dedicated try-on models (numbers are not comparable across papers)
- No single leaderboard exists. Each 2025–26 paper claims state of the art against its own chosen baselines, and papers differ on resolution (1024×768 vs 512×384) and on paired vs unpaired protocols — [Mobile-VTON (arXiv 2603.00947)](https://arxiv.org/pdf/2603.00947); [MC-VTON (arXiv 2501.03630)](https://arxiv.org/pdf/2501.03630); [Controllable flow fields, Springer 2026](https://link.springer.com/article/10.1007/s00530-026-02660-9)
- In the Voost paper's re-evaluation (unpaired), VITON-HD FID/KID: CatVTON 9.141/1.267, Leffa 9.442/1.249, IDM-VTON 9.613/1.639. DressCode: CatVTON 5.424/1.549, Leffa 5.462/1.528 — [Voost (arXiv 2508.04825)](https://arxiv.org/pdf/2508.04825)
- DS-VTON's VITON-HD table (the snippet does not say whether paired or unpaired): IDM-VTON FID 9.10/KID 1.06, CatVTON 9.40/1.27, Leffa 9.38/0.92, FitDiT 9.33/0.89 — [DS-VTON (arXiv 2506.00908)](https://arxiv.org/html/2506.00908v1)
- On a harder, less curated test set (LS-TON, unpaired), the same models score about 4–5× worse: IDM-VTON FID ≈46.6/KID ≈19.9, CatVTON ≈41.4/11.9, Leffa ≈45.6/14.0 — [UR-VTON (arXiv 2508.07680)](https://arxiv.org/pdf/2508.07680)
- FitDiT (DiT-based, late 2024, older) reported a 71.6% KID reduction over the second-best method (OOTDiffusion) on unpaired VITON-HD — [FitDiT (arXiv 2411.10499)](https://arxiv.org/html/2411.10499.pdf)
- DeCo-VTON (Nov 2025) reports the best FID, KID and LPIPS among UNet-based methods on paired VITON-HD, trailing Leffa only on SSIM — [DeCo-VTON (arXiv 2511.18775)](https://arxiv.org/html/2511.18775). Leffa's own paper is Meta's "Learning Flow Fields in Attention for Controllable Person Image Generation" — [arXiv 2412.08486](https://arxiv.org/pdf/2412.08486)
- Mobile-VTON (Mar 2026) runs fully offline on-device at 1024×768. Its authors claim it matches or beats server-based baselines on VITON-HD and DressCode. Fine-tuned on DressCode, it improves SSIM by 1.82%, LPIPS by 13.9% and KID by 9.5% — [Mobile-VTON (arXiv 2603.00947)](https://arxiv.org/pdf/2603.00947)
- A 2026 method that freezes the pretrained diffusion U-Net and trains only a flow module claims state of the art on VITON-HD and DressCode, with fewer trainable parameters and less training memory — [Springer Multimedia Systems 2026](https://link.springer.com/article/10.1007/s00530-026-02660-9)
- Other 2025–26 successors worth listing:
  - Multi-garment: MuGa-VTON — [arXiv 2508.08488](https://arxiv.org/pdf/2508.08488)
  - Mask-free: TAMF-VTON — [arXiv 2607.14807](https://arxiv.org/pdf/2607.14807)
  - Training-free: UR-VTON — [arXiv 2508.07680](https://arxiv.org/pdf/2508.07680) and OmniVTON++ — [arXiv 2602.14552](https://arxiv.org/pdf/2602.14552)
  - Multi-reference acceleration: FastFit — [arXiv 2508.20586](https://arxiv.org/html/2508.20586v1)
  - Native-2K multi-garment: WearWow — [arXiv 2607.19923](https://arxiv.org/pdf/2607.19923)
  - Robust multi-item: Tstars-Tryon 1.0 — [arXiv 2604.19748](https://arxiv.org/pdf/2604.19748)
  - Layering: LVTON — [arXiv 2607.22924](https://arxiv.org/pdf/2607.22924)
  - Outfit plus accessories dataset: Garments2Look — [arXiv 2603.14153](https://arxiv.org/pdf/2603.14153)
  - Benchmark suites: OpenVTON-Bench — [arXiv 2601.22725](https://arxiv.org/html/2601.22725v1) and VTBench — [arXiv 2505.19571](https://arxiv.org/html/2505.19571v1)

#### General-purpose image models used for outfit transfer
- Oxygen-TryOn (Jul 2026) is built on JoyAI-Image-Edit. It claims to match or beat the proprietary Nano Banana Pro, GPT-Image-2 and Seedream 5 Lite on consistency and realism for single-item try-on, and to lead on multi-item try-on. The scores come from per-dimension VLM judges on the TStars-VTON benchmark plus an in-house benchmark. It reports an overall score of 9.36 vs 8.77 for the next-best re-evaluated system, and lists Nano Banana Pro's item-fidelity score at 8.60. The snippet figures are partly inconsistent (Oxygen's own item fidelity appears as both 9.10 and 8.03), so check the paper — [Oxygen-TryOn (arXiv 2607.21694)](https://arxiv.org/html/2607.21694v1); [AI Weekly summary](https://aiweekly.co/alerts/oxygen-tryon-claims-sota-virtual-try-on-over-gpt-image-2-flux2); [project page](https://oxygenvision.github.io/Oxygen-TryOn/)
- A 2026 multi-garment paper reports that Nano Banana Pro struggles with strict structural consistency in multi-garment settings — [WearWow (arXiv 2607.19923)](https://arxiv.org/pdf/2607.19923). The attribution comes from a search summary and should be checked.
- FASHN's own comparison page says Gemini (Nano Banana) is good at keeping a single garment unchanged on a single image, roughly on par with FASHN. FASHN claims better consistency across a large catalog. This is a vendor claim — [FASHN vs Gemini](https://fashn.ai/compare/fashn-vs-gemini)
- A small, anecdotal developer test used four hard Indian garments. FASHN turned a net saree into a short dress and wrapped a saree like a sarong. Nano Banana Pro kept the drape and a sequinned blouse. The automated judge did not catch the garment-type error — [GitHub PR, AhmedFahim13/eos #7](https://github.com/AhmedFahim13/eos/pull/7)
- One hands-on blog test scored FASHN 9.1/10 for garment fidelity, including striped shirts and graphic tees — [WeShop blog](https://www.weshop.ai/blog/virtual-try-on-vs-photoshoots-is-ai-finally-winning-the-fashion-game/)
- Researchers used Qwen-Image-Edit as the base model for reinforcement learning with a dimension-wise garment-fidelity reward. They report better match to the reference garment in global structure and local detail — [Beyond Global Realism (arXiv 2608.29804)](https://arxiv.org/abs/2608.29804)
- FitVTON is built on FLUX.1 Kontext with two LoRA adapters — [FitVTON project page](https://zenoning.github.io/FitVTON/). fal hosts a FLUX.2 LoRA "virtual-tryon" endpoint — [fal](https://fal.ai/models/fal-ai/flux-2-lora-gallery/virtual-tryon)

#### Commercial try-on APIs and prices
- **FASHN Virtual Try-On v1.6:** 1 credit per output image. On-demand pricing is about $0.075 per image and output is 864×1296. v1.5 output was 576×864, also at $0.075 on fal — [FASHN v1.6 docs](https://docs.fashn.ai/api-reference/tryon-v1-6); [FASHN API pricing](https://help.fashn.ai/plans-and-pricing/api-pricing); [fal v1.6](https://fal.ai/models/fal-ai/fashn/tryon/v1.6/llms.txt); [fal v1.5](https://fal.ai/models/fal-ai/fashn/tryon/v1.5). A 2025 FASHN post mentioned volume discounts possibly below $0.04 per image; their current status is unconfirmed — [FASHN blog](https://fashn.ai/blog/pricing-update-for-developer-api)
- **Google Vertex AI Virtual Try-On** (virtual-try-on-001, plus virtual-try-on-preview-08-04):
  - The docs point to the Imagen section of the Vertex AI pricing page for pricing.
  - A third-party aggregator lists $0.06 per image and a scheduled deprecation date of 2027-03-15. Both are unverified.
  - The quota is 50 online prediction requests per minute per base model per region.
  - The docs now also appear under a "Gemini Enterprise Agent Platform" path.
  - Sources: [VTO-001 docs](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/imagen/virtual-try-on-001); [VTO API reference](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-reference/virtual-try-on-api?hl=en); [Preview 08-04 docs](https://cloud.google.com/vertex-ai/generative-ai/docs/models/imagen/virtual-try-on-preview-08-04?hl=en); [Maxim aggregator](https://www.getmaxim.ai/bifrost/model-library/compare/vertex_ai/virtual-try-on-001); [Gemini Enterprise Agent Platform docs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/vto/virtual-try-on-001)
- **Kling (Kuaishou) Kolors Virtual Try-On v1.0/v1.5:** $0.07 per call. Kling's own API page says the capability will be retired on 15 Sep 2026 and recommends the Kling Image 3.0 models instead, so as of today it may already be offline — [Kling VTO API doc](https://kling.ai/document-api/api/image/virtual-try-on.md); [Kling pricing](https://kling.ai/document-api/pricing/base/image.md); [fal Kolors v1.5](https://fal.ai/models/fal-ai/kling/v1-5/kolors-virtual-try-on/llms.txt); [PiAPI](https://piapi.ai/virtual-try-on). A comparison article puts Google at about $0.06 and Kling at about $0.07 per try-on image — [Picasso IA blog](https://blog.picassoia.com/virtual-try-on-api-free-google-and-kling-options-compared)
- **Amazon Nova Canvas (Bedrock):** virtual try-on added on 2 Jul 2025. It takes a person image as the source and a garment as the reference. It is available in US East (N. Virginia), Tokyo and Ireland — [AWS What's New](https://aws.amazon.com/about-aws/whats-new/2025/07/amazon-nova-canvas-virtual-try-on-style-options-image-generation); [AWS News Blog](https://aws.amazon.com/blogs/aws/amazon-nova-canvas-update-virtual-try-on-and-style-options-now-available)
- **Open model vs commercial:** an open CatVTON with attention-only fine-tuning (3.2 GPU-hours on 24.9k automatically paired e-commerce photos) beat FASHN VTON 1.5 on aggregate ethnic-wear metrics, at about 20× lower inference cost (self-reported) — [LiveMirror (arXiv 2611.30461)](https://arxiv.org/abs/2611.30461)

#### Speed and compute for stills
- Tstars-Tryon 1.0 uses both CFG distillation and step distillation and still needs about 3.92 s per single-garment try-on — [arXiv 2604.19748](https://arxiv.org/pdf/2604.19748)
- DirectTryOn (May 2026) samples in one step with CFG disabled. It takes 0.48 s end-to-end, including preprocessing, on a "PPU-810E" accelerator (not a standard GPU) — [DirectTryOn (arXiv 2605.12939)](https://arxiv.org/pdf/2605.12939)
- On an RTX 4080 (16 GB), a 4-step, no-CFG CatVTON-class model at 384×512 produces one result every 370–490 ms — [LiveMirror (arXiv 2611.30461)](https://arxiv.org/abs/2611.30461)

#### Known failure modes
- **Metrics miss garment fidelity.** PSNR, SSIM, KID and FID "struggle to measure the consistency between the generated and reference garments." The proposed DAT framework scores seven dimensions instead: silhouette, color, neckline and sleeve shape, major decoration and structure, material texture, fine-detail fidelity, and logo preservation. Its 8B judge reportedly outperforms Gemini-3.1, Qwen3.7-plus and GPT-5.5 as an assessor (self-reported). Its training labels were generated with Gemini-3.1 — [Beyond Global Realism (arXiv 2608.29804)](https://arxiv.org/abs/2608.29804)
- **Fit and size hallucination.** Diffusion try-on treats the task as 2D inpainting. Outputs look realistic but misrepresent fit across body shapes. Even when Nano Banana is given explicit garment and body sizes in the prompt, it produces "neutral fit" results — [FitVTON (arXiv 2606.12012)](https://arxiv.org/html/2606.12012v1). FID and KID can reward matching the benchmark's overall look over fit accuracy, and some fit-correct geometric changes are penalized — [FitVTON PDF](https://arxiv.org/pdf/2606.12012)
- **Garment-type and drape errors on unusual garments:** for example, a saree rendered as a short dress — [GitHub PR](https://github.com/AhmedFahim13/eos/pull/7)
- **Multi-garment structural consistency** is a weak point even for the strongest general models — [WearWow (arXiv 2607.19923)](https://arxiv.org/pdf/2607.19923)
- **Older but indicative (2023):** StreetTryOn cannot relight, inherits bad hand generation from Stable Diffusion, and "does not always preserve garment details" — [StreetTryOn (arXiv 2311.16094)](https://arxiv.org/pdf/2311.16094)

### Inferences
- The 4–5× FID gap between curated benchmarks (VITON-HD ≈ 9) and in-the-wild images (≈ 41–47) suggests that marketing demos are close to best case. The home mirror can work in the product's favour: a fixed camera, controlled lighting and guided frontal poses push conditions back toward the studio-like settings where these models score well.
- This service starts with a big input advantage over consumer apps. The garments are digitized by a team, so clean, high-resolution, multi-view garment images are available, which is the best case for these models. The team can also do human QA of each output before the client sees it. Garment-region QA matters most for luxury items with logos, monograms, intricate prints and embellishment, which are exactly the dimensions DAT shows global metrics ignore.
- Generating stills costs very little next to a premium service. For example, 300 wardrobe items × 5 renders = 1,500 images, which is about $112 at FASHN's list price or about $90 at the unofficial $0.06 Vertex price.
- Vendors are retiring dedicated try-on endpoints or folding them into general image models: Kling's try-on is set for retirement in Sep 2026, and a Vertex try-on deprecation date of Mar 2027 is reported but unverified. A provider-agnostic design, or an on-prem open model, lowers lock-in risk.
- Because of "neutral fit," a generative still should never be shown or promised as evidence of fit.

### Gaps
- No independent head-to-head of Nano Banana Pro, GPT-Image-2, Seedream 5, FLUX Kontext/FLUX.2 or Qwen-Image-Edit against FASHN/Vertex on the same garment set with human raters was found.
- No measured rates were found for logo or text fidelity, complex-pattern fidelity, layering, accessories, skin-tone or identity preservation, or body-shape bias.
- Per-image API prices for Nano Banana Pro, GPT-Image-2, FLUX Kontext and Seedream were not retrieved (the search budget was used up).
- Original numbers for TryOnDiffusion, OOTDiffusion, StableVITON, IDM-VTON and Any2AnyTryon were not retrieved. The following background is unverified, from prior knowledge, and should be checked:
  - TryOnDiffusion (Google, CVPR 2023, older) used a "Parallel-UNet" and powered Google Shopping's 2023 try-on on real models.
  - CatVTON was presented as a lightweight model (under 1B parameters, under 8 GB of VRAM at 1024×768).
  - "Nano Banana" is Gemini 2.5 Flash Image, and "Nano Banana Pro" is Gemini 3 Pro Image.
- GPU and VRAM requirements for FLUX- or Qwen-scale editing models running on-prem were not retrieved.

## 2. Consumer launches (Google Search try-on, Doppl, Amazon, Zalando, Walmart/Zeekit and others)

### Takeaway
Generative try-on from a single photo is now a free, mass-market feature. Google Search's "try it on" with your own full-body photo launched in the US in July 2025, reached Australia, Canada and Japan in October 2025, and spread through more of APAC, LatAm and the UK into 2026. Google Labs' Doppl adds AI-generated motion videos. These tools are styling visualizations, not fit tools. The fit-oriented launches are separate and more conservative: Zalando's 3D-avatar size comparison (up to 40% fewer returns in pilots, self-reported) and Amazon's AI size tools, which replace its "Try Before You Buy" program.

### Cited Findings
- **Google Search try-on.** It launched in the US in July 2025 — [TechCrunch, 24 Jul 2025](https://techcrunch.com/2025/07/24/googles-new-ai-feature-lets-you-virtually-try-on-clothes). In October 2025 it added shoes and expanded to Australia, Canada and Japan — [TechCrunch, 8 Oct 2025](https://techcrunch.com/2025/10/08/googles-virtual-try-on-shopping-tool-expands-to-more-countries-now-lets-you-try-on-shoes/); [Search Engine Land](https://searchengineland.com/google-virtual-try-on-shoes-expands-internationally-463158); [Search Engine Roundtable](https://www.seroundtable.com/google-try-on-shoes-expands-40233.html); [Android Central (Canada)](https://www.androidcentral.com/apps-software/googles-ai-try-on-tool-expands-to-canada-bringing-the-fitting-room-to-your-phone)
- **Further Google rollouts** were reported in the Philippines, Malaysia (Google Malaysia blog, June 2026), Latin America (blouses, pants, dresses), wider APAC and the UK. The workflow: tap "try it on" on a product listing, upload a full-length photo, and see the result "within moments." Exact dates of each rollout are unconfirmed — [Philstar](https://interaksyon.philstar.com/?p=315630); [Google Malaysia blog, Jun 2026](https://malaysia.googleblog.com/2026/06/); [The Tech Outlook](https://www.thetechoutlook.com/new-release/software-apps/googles-virtual-try-on-feature-now-available-in-latin-america/); [Campaign Asia](https://www.campaignasia.com/article/google-s-expands-its-ai-powered-shopping-experience-to-asia-pacific/4bxzqnnzrc8pj6pbvemgh18c4h); [TechRound UK](https://techround.co.uk/news/uk-googles-ai-try-on-feature/)
- **Doppl.** An experimental Google Labs app launched 26 June 2025 on iOS and Android in the US. The user uploads a full-body photo plus photos or screenshots of outfits (from social media, blogs or friends). The app generates an image of the user wearing the outfit and can animate it into a video "to see how an outfit might look with motion" — [Google blog](https://blog.google/technology/google-labs/doppl/); [TechCrunch, Jun 2025](https://techcrunch.com/2025/06/26/google-launches-doppl-a-new-app-that-lets-you-visualize-how-an-outfit-might-look-on-you); [App Store listing](https://apps.apple.com/us/app/doppl-google/id6741596720)
- In December 2025 Doppl added a shoppable discovery feed that turns static try-ons into AI-generated videos — [TechCrunch, 8 Dec 2025](https://techcrunch.com/2025/12/08/googles-ai-try-on-app-doppl-adds-a-shoppable-discovery-feed); [Google blog](https://blog.google/technology/google-labs/discover-new-outfits-try-them-on-and-shop-from-doppls-new-discovery-feed/)
- Reviewers report that Doppl blocks suggestive or inappropriate clothing and blocks try-ons of public figures. One review says the app "has some wrinkles" and recommends uploading several full-body photos for better results — [Tom's Guide](https://www.tomsguide.com/ai/i-just-tested-googles-doppl-app-that-lets-you-try-on-clothes-with-ai-and-it-blew-me-away); [Engadget](https://www.engadget.com/ai/googles-new-ai-app-doppl-lets-you-try-on-outfits-virtually-120014003.html)
- **Amazon.** It is retiring the "Try Before You Buy" program at the end of January (the year is not shown in the search snippet) and steering shoppers to AI virtual try-on and size recommendations — [TechRadar](https://techradar.com/computing/artificial-intelligence/amazon-thinks-ai-helping-you-buy-clothes-is-better-than-you-sending-back-whatever-doesnt-fit). Amazon's earlier "Virtual Try-On for Shoes" is AR, not generative, and ran on iOS in the US and Canada — [TechCrunch](https://techcrunch.com/?p=2332818). Nova Canvas offers try-on to developers (see section 1) — [AWS](https://aws.amazon.com/about-aws/whats-new/2025/07/amazon-nova-canvas-virtual-try-on-style-options-image-generation)
- **Zalando.**
  - Its virtual fitting room builds a 3D avatar from the customer's body measurements, so customers can compare how different sizes of the same item could look on their body shape.
  - Pilots ran with selected brands, including Levi's, and cut return rates "by up to 40%," with the biggest effect in jeans (self-reported).
  - Zalando plans to roll the fitting room out to all customers in 2026 and expand the assortment.
  - Its AI assistant gives sizing advice based on data from 53 million customers, and 22 million people used the assistant in 2026.
  - "Style It" previews full looks on an AI-generated avatar.
  - Zalando has also started rolling out virtual try-on for beauty products.
  - Sources: [Zalando: finding the right size](https://corporate.zalando.com/en/node/11013); [Zalando CPHFW AW26](https://corporate.zalando.com/en/node/10943); [Zalando strategy](https://corporate.zalando.com/en/node/10800); [Modaes](https://www.modaes.com/global/companies/zalando-is-refining-its-ai-assistant-using-sizing-data-from-53-million-customers); [RetailDetail](https://www.retaildetail.eu/news/fashion/zalando-trials-virtual-fitting-room)
- **Walmart (older, 2021–2022).** Walmart bought Zeekit in 2021 and launched "Choose My Model" in March 2022. "Be Your Own Model" followed in September 2022 on iOS, covering 270,000+ women's apparel items. Walmart said it "uses algorithms and machine learning to simulate a more realistic fit" rather than overlaying a photo. No 2025–26 status was found — [Walmart, Sep 2022](https://corporate.walmart.com/news/2022/09/15/walmart-levels-up-virtual-try-on-for-apparel-with-be-your-own-model-experience); [Walmart, Zeekit, Mar 2022](https://corporate.walmart.com/newsroom/2022/03/02/walmart-launches-zeekit-virtual-fitting-room-technology); [TechCrunch 2022](https://techcrunch.com/2022/09/14/walmart-introduces-virtual-try-on-tech-which-uses-customers-own-photos-to-model-the-clothing)

### Inferences
- The free consumer baseline is now "one photo in, a plausible image within moments, and optionally a short video." To justify a premium, the service has to visibly beat that. It can do so with: identity capture from many photos, many poses, controlled lighting, the client's own exact garments, combinations from the whole wardrobe, and human-checked output.
- The largest platforms keep "look" (generative imagery) separate from "fit" (3D avatars built from measurements, or size recommendations). That split is the honest positioning for this product too.
- Consumer guardrails, such as Doppl's public-figure block, may refuse wealthy or famous clients. A private deployment needs its own consent, identity-verification and content policy rather than relying on consumer apps.

### Gaps
- No scale metrics (users, try-ons per day) or published quality evaluations were found for Google try-on or Doppl.
- No new Amazon generative clothing try-on launch in 2026 was confirmed, and the year of the Try Before You Buy retirement was not confirmed. From prior knowledge (unverified), it was likely January 2025.
- No 2025–26 status was found for Walmart's Be Your Own Model.
- Other consumer launches were not covered because the search budget ran out: Perfect Corp/YouCam, Myntra, Shein, Alibaba/Taobao, and Snap's shopping Lenses. Tstars-Tryon may be Alibaba/Taobao's, but this is unverified.

## 3. Video try-on and real-time / streaming generative try-on

### Takeaway
Offline video try-on (MagicTryOn, DreamVVT, CatV2TON, ViViD and 2026 successors) looks good on curated benchmarks but degrades on in-the-wild footage. Real-time generative try-on became demonstrable in 2026, but only with compromises:
- LiveVVT streams at about 22 FPS after a 1.56 s start, at low resolution (512×384).
- LiveMirror runs on a single 16 GB RTX 4080. It generates a new photoreal keyframe every 370–490 ms and warps it to about 25 FPS at 720p.
- Decart's cloud Lucy VTON claims 30 fps at 720p for $0.02 per second, plus network latency.

No sourced system shows photoreal, full-resolution, freshly generated try-on in every frame at 60 fps.

### Cited Findings
- **LiveVVT (Aug 2026)** is a "rolling streaming diffusion framework." It keeps bounded bidirectional denoising inside a window and runs causal recurrence across windows. It uses a recurrent temporal memory plus a persistent global appearance memory, with few-step distillation. The first chunk arrives in 1.56 s, after which it sustains 22.39 FPS, with about 0.5 s per update once running. It is 26× lower-latency and 11× higher-throughput than a comparably sized offline baseline. One summary gives the benchmark resolution as 512×384. The summaries do not name the GPU — [LiveVVT (arXiv 2608.26714)](https://arxiv.org/abs/2608.26714); [Moonlight review](https://www.themoonlight.io/en/review/livevvt-high-fidelity-video-virtual-try-on-in-real-time); [Pith review](https://pith.science/paper/2608.26714)
- **LiveMirror (Nov 2026; Rout & Sabut)** runs a live diffusion try-on mirror on a single 16 GB consumer GPU (an RTX 4080):
  - A diffusion try-on at 384×512 takes 10–15 camera frames to produce one result. Run synchronously, the mirror drops to 2–3 FPS.
  - Its asynchronous keyframe design never lets generation block the display. Every displayed frame is an optical-flow warp of the latest keyframe, and new keyframes are cross-faded in.
  - It produces one keyframe every 370–490 ms on a synthetic 1280×720 two-person video. A secondary summary reports a display rate of about 25 FPS at 720p.
  - The authors stress that "generation latency sets the age of the garment on screen, not the frame rate."
  - The denoiser uses 4 steps with no CFG. Reaching 300 ms keyframes at 720p would need a 1–2-step distilled student, which is future work.
  - The authors call it the first measured, open description of a diffusion-based live try-on mirror on consumer hardware (a self-claim).
  - Sources: [LiveMirror (arXiv 2611.30461)](https://arxiv.org/abs/2611.30461); [HTML version](https://arxiv.org/html/2611.30461); [DevFeed summary](https://devfeed.tech/articles/livemirror-real-time-diffusion-virtual-try-on-on-a-consumer-gpu-and-its-self-supervised-adaptation-to-indian-ethnic-wear-151139)
- **StreamDiffusionV2 (MLSys 2026)** is general video-to-video, not try-on. It reaches 61.57 FPS with a 1.3B model at 512×512 using one step, and focuses on time-to-first-frame under live-streaming constraints — [StreamDiffusionV2 (MLSys 2026)](https://proceedings.mlsys.org/paper_files/paper/2026/file/698cfaf72a208aef2e78bcac55b74328-Paper-Conference.pdf)
- **Decart Lucy (cloud, vendor claims).**
  - Decart's platform describes Lucy Virtual Try-On as "holding garment fit stable frame to frame with zero perceptible latency." A "fast mode" gives lower latency and higher throughput at connect time — [Decart platform: Lucy VTON](https://platform.decart.ai/models/lucy-vton)
  - Coverage of Lucy 2.6 reports 720p at 30 fps real-time, a 20 fps batch mode, and pricing of $0.02 per second ($0.04 in fast mode). Real-time output is capped at 720p, and single-pass generation can struggle with rapid camera movement, occlusion and small moving objects. A 30 fps model target does not guarantee 30 fps delivered once capture, networking, inference and playback are included. The headline is that Lucy 2.6 "stops AI video faces and clothes from drifting" — [AlphaSignal](https://alphasignal.ai/news/decart-s-lucy-2-6-stops-ai-video-faces-and-clothes-from-drifting)
  - Decart claims Lucy 2.5 runs at 30 FPS and 1080p with "near-zero latency" — [Decart: Lucy 2.5](https://decart.ai/publications/lucy-2-5-raising-the-bar-for-live-ai)
  - Community and third-party posts claim under 40 ms at 720p, and one cites "100 FPS," which conflicts with the 30 fps figure — [HF community blog](https://huggingface.co/blog/ResterChed/lucy-2-5-real-time-ai-video); [XiaoHu](https://best.xiaohu.ai/en/article/decart-lucy-2-5-realtime/). See also [Lucy 2 announcement](https://decart.ai/publications/lucy-2-introducing-sota-video-generation-in-realtime) and [Lucy 2.1 on fal](https://fal.ai/lucy-2.1)
- **Offline video try-on quality (ViViD-S, UniVVT's table; lower VFID is better).**
  - Paired VFID_I: ViViD 17.29, CatV2TON 13.60, DreamVVT 11.02, MagicTryOn 8.40.
  - Unpaired VFID_R: MagicTryOn 0.32, DreamVVT 0.43, CatV2TON 0.53.
  - Source: [UniVVT (arXiv 2608.05745)](https://arxiv.org/html/2608.05745v1)
- Reproductions of the same benchmark disagree. In iTryOn's table, MagicTryOn scores 12.20 and DreamVVT 11.02 — [iTryOn (arXiv 2605.21431)](https://arxiv.org/html/2605.21431). In LiveVVT's table, MagicTryOn scores 16.15 and CatV2TON 20.69 — [LiveVVT](https://arxiv.org/html/2608.26714)
- On the harder in-the-wild TripVVT-Bench, CatV2TON's VFID_I is 34.23 and MagicTryOn's is about 22.92 — [InstructVVT (arXiv 2608.14070)](https://arxiv.org/pdf/2608.14070); [TripVVT (arXiv 2604.27958)](https://arxiv.org/pdf/2604.27958). MagicTryOn has about 14B parameters — [iTryOn](https://arxiv.org/pdf/2605.21431); [MagicTryOn (arXiv 2505.21325)](https://arxiv.org/pdf/2505.21325)
- Other video try-on work:
  - RealVVT — [arXiv 2501.08682](https://arxiv.org/pdf/2501.08682)
  - Mask-free BooM-VVT — [arXiv 2609.04120](https://arxiv.org/pdf/2609.04120)
  - Lightweight DiT with one-time garment injection ("Once Is Enough") — [arXiv 2510.07654](https://arxiv.org/pdf/2510.07654)
- **Consumer use of video generation for try-on:** Doppl animates a still try-on into a motion video — [Google blog](https://blog.google/technology/google-labs/doppl/)

### Inferences
- **Frame-budget arithmetic.** At 30 fps each frame has 33.3 ms, and at 60 fps 16.7 ms. A 370–490 ms keyframe is therefore 11–15 frames old at 30 fps and 22–29 frames old at 60 fps. The warp keeps the display smooth, but garment appearance trails body motion by about 0.4–0.5 s. Slow posing ("turn left, turn right") will look convincing. Fast turns, arm raises and walking will show lag, smearing or texture swimming. LiveVVT's 1.56 s start equals about 47 frames at 30 fps before the first output.
- **Resolution gap.** 512×384 or 720p output is far below what a life-size, mirror-grade display would show. Upscaling would be needed, which puts the fine-detail and logo fidelity luxury clients care about at risk.
- **Cloud cost and privacy.** At $0.02 per second, cloud real-time costs $1.20 per minute, or $72 per hour of mirror use ($144 per hour in fast mode). It also adds network latency and means streaming video of the client's body out of the home, a privacy concern for wealthy clients.
- **Honest 2026 promise.** A "live styling preview whose garment detail refreshes a few times per second" is defensible. A "photoreal mirror at 60 fps" is not.

### Gaps
- The GPU used for LiveVVT's 22.39 FPS, its quality at higher resolution, and its behaviour under fast motion were not confirmed.
- No sourced end-to-end motion-to-photon latency was found for any generative mirror.
- API prices per second of video for Veo, Kling and Sora, and generation times for Doppl-style image-to-video, were not retrieved (the search budget was used up).
- No independent test of Decart Lucy VTON's garment fidelity (logos, patterns) was found.

## 4. 3D/graphics route: parametric bodies, body measurement, personalized avatars, cloth simulation, fit prediction

### Takeaway
The 3D route can run in real time: neural garment simulation needs about 1–5 ms of network time per frame, and Gaussian avatars render in real time. It is also the only route that can reason about fit physically. But photoreal personalized clothed avatars with transferable garments are still research-grade (LayGA, Gaussian Wardrobe, AvatarVTON), and fit prediction is coarse. Body-measurement error is about 1.5–3 cm by vendor claims, with sparse independent validation. CLO3D-class simulation reproduces overall silhouette but not fine fit, pressure or fabric-specific behaviour. "Does this still fit me?" can honestly be answered as a coarse, confidence-qualified indicator, not a reliable centimetre-level verdict.

### Cited Findings

#### Body measurement from images or scans
- **3DLOOK (company claims).** About 96–97% measurement accuracy, with a "typical absolute error of 1.5–2.0 cm depending on body part." This comes from internal validation using five repeated scans per person against measurements taken by expert pattern-makers, with the methodology available only under NDA. Other 3DLOOK pages say "1.5–2.2 cm for most measurements" and "within 3 cm for most measurements" — [3DLOOK accuracy article](https://3dlook.ai/?p=44386); [3DLOOK](https://3dlook.ai/?p=41875); [3DLOOK](https://3dlook.ai/?p=42115)
- **Independent studies.**
  - A 46-adult study found that a smartphone app using a full rotation in front of the camera was about as reliable as larger scanners. An app using two 2D images produced larger errors, though they were "acceptable for some applications" — [European Journal of Clinical Nutrition 2024](https://link.springer.com/article/10.1038/s41430-024-01424-w)
  - Smartphone 3D avatar reconstruction had a technical error of measurement averaging 0.5 cm (0.9%) across common circumferences. This is repeatability, not accuracy, and the app was not named — [PMC11491362](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11491362/)
  - A 2026 preprint on smartphone photogrammetry (PolyCam) found that, with subject motion eliminated, the mean PolyCam reading differed from the mean tape reading by less than 3.5 mm at all four landmarks — [arXiv 2608.12827](https://arxiv.org/pdf/2608.12827)
  - A systematic review found "no clear consensus" on the accuracy, reliability or validity of smartphone and tablet 3D scanning — [Frontiers in Medicine 2024](https://www.frontiersin.org/articles/10.3389/fmed.2024.1485450/full) (attribution from a search summary)
- **Bodygram.** No centimetre-level error figure was found. In a body-fat study, every smartphone tool underestimated body-fat percentage against DXA, with mean biases from −1.2% (ZOZOFit) to −2.1% (Bodygram) — [ScienceDirect 2026](https://www.sciencedirect.com/science/article/pii/S2405457726004882). A medRxiv study described a smartphone computer-vision body-composition app as "reliable but biased" against BODPOD and InBody — [medRxiv 2025](https://www.medrxiv.org/content/10.1101/2025.08.01.25332763.full.pdf)
- A University of Manchester conference paper tested 3DLOOK and MeThreeSixty home self-scans against ISO 20685. Its results were not retrieved — [3DBODY.TECH 2022](https://proc.3dbody.tech/papers/2022/2233idrees-abs.pdf)

#### Personalized and layered avatars
- **LayGA (SIGGRAPH 2024, older)** separates the body and the clothing into two Gaussian layers learned from multi-view video, giving "photorealistic animatable clothing transfer." It uses a two-stage pipeline with Laplacian-based transfer to different bodies and a collision-resolving step — [ACM](https://dl.acm.org/doi/fullHtml/10.1145/3641519.3657501); [project page](https://jsnln.github.io/layga/index.html); [arXiv 2405.07319](https://arxiv.org/pdf/2405.07319)
- A later paper says LayGA relies heavily on multi-view garment data and falls back to its baseline, Animatable Gaussians, when only one garment image is available. The search summary attributes this to a paper in the same result set (AvatarVTON or Gaussian Wardrobe) — [AvatarVTON (arXiv 2510.04822)](https://arxiv.org/pdf/2510.04822)
- D3GA is concurrent work on Gaussian layered humans but does not focus on garment transfer (as characterized in LayGA) — [LayGA, ACM](https://dl.acm.org/doi/fullHtml/10.1145/3641519.3657501)
- **2025–26 follow-ups:**
  - Gaussian Wardrobe (Mar 2026): garments as distinct, shape-agnostic 3D Gaussian models for free-form virtual try-on — [arXiv 2603.04290](https://arxiv.org/pdf/2603.04290)
  - AvatarVTON (2025): 4D try-on for animatable avatars from single-image garment references — [arXiv 2510.04822](https://arxiv.org/pdf/2510.04822)
  - AvatarMix: identity-preserving outfit composition across avatars — [arXiv 2606.03506](https://arxiv.org/pdf/2606.03506)
  - Simulation- and try-on-ready avatars from a single camera — [arXiv 2610.34223](https://arxiv.org/pdf/2610.34223)
  - Forwardrobe: garment-aware Gaussian avatars from a single image — [arXiv 2607.29106](https://arxiv.org/pdf/2607.29106)
  - Meta's older "Dressing Avatars": deep photorealistic appearance for physically simulated clothing — [arXiv 2206.15470](https://arxiv.org/pdf/2206.15470)
  - Dataset: 4D-DRESS — [arXiv 2404.18630](https://arxiv.org/pdf/2404.18630)
- **Meta Relightable Gaussian Codec Avatars (CVPR 2024, older)** use 3D Gaussians rendered by splatting, with learnable radiance transfer (diffuse spherical harmonics plus specular spherical Gaussians). The paper claims "real-time relighting with all-frequency reflections" and demonstrated it on a tethered consumer VR headset — [arXiv 2312.03704](https://arxiv.org/html/2312.03704v2); [project page](https://shunsukesaito.github.io/rgca). URAvatar (SIGGRAPH Asia 2024) builds relightable avatars from a single phone scan and animates and relights them in real time — [arXiv 2410.24223](https://arxiv.org/html/2410.24223v1)

#### Real-time cloth simulation (classical and neural)
- HOOD runs at about 25–50 ms per frame across test garments, as measured by HyperBones. HyperBones itself runs at about 1 ms per frame for a garment of about 7k degrees of freedom on an RTX A6000, 24–38× faster than HOOD — [HyperBones (arXiv 2605.20460)](https://arxiv.org/pdf/2605.20460)
- ClothTransformer's network forward pass takes about 4.9 ms per frame. Collision post-processing (about 10 iterations) adds about 30 ms on an RTX 4090, for about 52 ms per frame in total at 5k vertices — [ClothTransformer (arXiv 2605.27852)](https://arxiv.org/html/2605.27852)
- ContourCraft (SIGGRAPH 2024, older) is a GNN that simulates several garments at once and learns to resolve intersections between them. Its contribution is collision handling, not speed — [ACM](https://dl.acm.org/doi/fullHtml/10.1145/3641519.3657408); [ETH Research Collection](https://www.research-collection.ethz.ch/server/api/core/bitstreams/73d7893a-f2a2-4621-ae6a-e558f1ff2ef5/content)
- Explicit frictional contact in neural garment simulation (Oct 2026) takes about 86 ms per output frame, against 481 ms for the PPF baseline — [arXiv 2610.33492](https://arxiv.org/html/2610.33492). See also Neural Garment Dynamic Super-Resolution — [arXiv 2412.06285](https://arxiv.org/pdf/2412.06285)

#### Fit prediction accuracy
- **FitVTON (Jun 2026)** encodes size as text prompts and trains on simulated try-on data (the "GarmentCodeVTON" dataset). It adapts "hem position, tightness, and cuff elasticity to each body shape" and reports DressCode FID 5.21 and KID 1.21. It also introduces FittingEffect3K, 3,350 triplets scored for fit by a VLM aligned with human preference. Its limitation is coarseness: control comes from 16 body-size prototypes, so "continuous measurements and centimeter-level ease can't yet be specified" — [FitVTON (arXiv 2606.12012)](https://arxiv.org/html/2606.12012v1); [GitHub](https://github.com/ZenoNing/FitVTON); [project page](https://zenoning.github.io/FitVTON/). Related work: FIT dataset — [arXiv 2604.08526](https://arxiv.org/html/2604.08526v1); FitControler — [arXiv 2512.24016](https://arxiv.org/pdf/2512.24016); SiCo size-controllable try-on — [arXiv 2408.02803](https://arxiv.org/pdf/2408.02803)
- **CLO 3D compared with physical garments.**
  - In a study of 37 women, the simulation's accuracy and fidelity were "moderately good," but not good enough for participants to judge all important aspects of fit. Virtual pants looked like the real ones, but the relationship between garment and body was not accurately represented — [Journal of Fashion Business (KoreaScience)](https://koreascience.or.kr/article/JAKO201707851608467.pdf) (attribution from a search summary; the other candidate is [ResearchGate: 3D virtual fitting system on woman's garment](https://www.researchgate.net/publication/357653954_3D_virtual_fitting_system_on_woman's_garment))
  - A 2020 comparison of CLO 3D, V-Stitcher and Vidya concluded that 3D simulation "can represent the physical fit well," but reliable results need more parameters than physical fit assessment does — [Virtual Fit vs. Physical Fit, 3DBODY.TECH](https://www.3dbody.tech/cap/papers/2020/2021zangue.pdf)
  - CLO3D's pressure simulation overestimated pressure, especially in plaited fabrics — [Applied Sciences 2024](https://doi.org/10.3390/app142210697). CLO 3D also had trouble precisely distinguishing nylon from polyester — [ResearchGate](https://www.researchgate.net/publication/350381562_Evaluation_of_the_Accuracy_and_Practicability_of_Predicting_Compression_Garment_Pressure_Using_Virtual_Fit_Technology)
  - Real and virtual drape coefficients showed a "strong negative correlation (−0.944)" with "significant discrepancies." The sign is odd, so check the original — [Academia.edu](https://www.academia.edu/85238470/CLO3D_Simulation_versus_Real_Drape_Test_for_Assessment_of_Garment_Drape_Coefficient)
  - For machine-smocked garments (2026), CLO 3D reproduced the structure well at narrow row spacing but lost accuracy as spacing widened — [Journal of Engineered Fibers and Fabrics, SAGE 2026](https://journals.sagepub.com/doi/10.1177/15589250261489260)
- **Field evidence that fit information matters:** Zalando's measurement-driven 3D-avatar fitting room cut returns by up to 40% in pilots (self-reported) — [Zalando](https://corporate.zalando.com/en/node/11013)

### Inferences
- **"Does this still fit me?"** The product has an unusual advantage: both the body and each garment are known. The garment's measurements and fabric can be recorded when it is digitized, and the client's body can be re-measured periodically by the mirror's cameras. Because repeatability (about 0.5 cm) is better than absolute accuracy (about 1.5–3 cm by vendor claims), tracking change against a baseline from when the garment was known to fit should be more reliable than predicting fit from scratch. This is a plausible design that has not been validated.
- **Size of the error.** Assume, without verification here, that typical size-grade steps are about 4–6 cm in circumference. Then a 1.5–3 cm measurement error is about a third to half of one size step. Only clear-cut cases (comfortably fits, clearly too small) can be called reliably, and borderline cases should be flagged for a physical try-on or a tailor.
- **Real-time budget for the 3D route.** The neural network itself fits a 60 fps budget (about 1–5 ms per garment), but collision handling, which layering needs, costs about 30 ms or more. Layered outfits are therefore the main obstacle to 60 fps in a physics-based mirror.
- **Capture requirement.** Photoreal personalized 3D avatars generally need multi-view capture of the person (LayGA uses multi-view video). The home-visit team could capture the client during the wardrobe visit. That capture hardware is outside this researcher's scope.

### Gaps
- No SMPL/SMPL-X fitting-accuracy figures, no Bodygram centimetre-level accuracy claims, and no independent validation of 3DLOOK were retrieved.
- No fps figures were retrieved for Meta Codec Avatars full-body with clothing, Animatable Gaussians, or LayGA rendering. RGCA and URAvatar appear to be head avatars, which is unverified, so they do not prove full-body clothed real-time quality.
- No numbers were retrieved for Unreal Chaos Cloth or ML Cloth, NVIDIA PhysX/Warp/Omniverse cloth, XPBD solvers or SNUG (the search budget was used up).
- No study was found that validates fit predictions against wearer-reported fit, especially for tailored or luxury garments.
- How "simulation-ready" scanned garments are (pattern extraction, measuring fabric parameters) is out of scope and was not researched.

## 5. Relighting and appearance consistency; difficult materials (sequins, sheer, satin)

### Takeaway
Lighting is a known weak spot. Diffusion try-on usually inherits the garment photo's lighting or invents shading. Papers explicitly flag the lack of relighting (StreetTryOn), and one notes that "very few works address the visual coherency of the rendered fashion items" in AR. 2026 work is progressing: LVTON's shading stage, Forwardrobe's split of base colour from shading, and relightable Gaussian avatars. No try-on-specific relighting benchmark was found. Sequins, sheer and net fabrics, satin sheen and embellishment are barely measured, and the evidence is anecdotal or comes from simulation studies showing material-specific weaknesses.

### Cited Findings
- StreetTryOn (2023, older) "cannot perform relighting," so garments do not adapt to the scene's illumination — [arXiv 2311.16094](https://arxiv.org/pdf/2311.16094)
- A front-facing mobile AR paper (2023, older) notes that "very few works address the visual coherency of the rendered fashion items" and estimates scene lighting from multiple cameras — [arXiv 2301.06143](https://arxiv.org/pdf/2301.06143)
- LVTON (2026; Feng, Chen, Shan, Kemelmacher-Shlizerman) has a first training stage that "models garment deformation, shading, and spatial placement" and reports realistic shading in in-the-wild scenes — [arXiv 2607.22924](https://arxiv.org/pdf/2607.22924)
- Forwardrobe separates garment appearance into a stable base colour and a shading layer, so the colour can change while the original shading is reapplied — [arXiv 2607.29106](https://arxiv.org/pdf/2607.29106)
- Relightable Gaussian Codec Avatars claim real-time relighting with all-frequency reflections — [arXiv 2312.03704](https://arxiv.org/html/2312.03704v2). URAvatar relights avatars "with the global illumination of diverse environments" — [arXiv 2410.24223](https://arxiv.org/html/2410.24223v1)
- A relightable Gaussian Splatting method for virtual production learns scene illumination from known background imagery rather than environment maps — [arXiv 2605.09024](https://arxiv.org/pdf/2605.09024)
- Garment-fidelity evaluation now treats "material texture" and "fine-detail fidelity" as separate dimensions because global metrics miss them — [arXiv 2608.29804](https://arxiv.org/abs/2608.29804)
- Anecdotal material evidence: a net saree was turned into a short dress (FASHN), while a sequinned blouse was preserved (Nano Banana Pro) — [GitHub PR](https://github.com/AhmedFahim13/eos/pull/7)
- On the simulation side, CLO 3D had trouble distinguishing nylon from polyester — [ResearchGate](https://www.researchgate.net/publication/350381562_Evaluation_of_the_Accuracy_and_Practicability_of_Predicting_Compression_Garment_Pressure_Using_Virtual_Fit_Technology). Virtual and physical drape showed significant discrepancies — [Academia.edu](https://www.academia.edu/85238470/CLO3D_Simulation_versus_Real_Drape_Test_for_Assessment_of_Garment_Drape_Coefficient)
- Rendering under measured reflectance and realistic illumination has existed for about 20 years (older) — [ResearchGate](https://www.researchgate.net/publication/228653149_Simulation_and_Visualisation_of_Virtual_Textiles_for_Virtual_Try-On)

### Inferences
- A home mirror can largely avoid the harmonization problem. With a fixed camera position, fixed or built-in mirror lighting, and optionally a captured light probe of the room, the lighting is known. If garments are digitized under known lighting, and with reflectance data for a 3D path, garment and person can be lit consistently.
- For sequins, metallics, sheer fabrics and satin, the generative route is likely to look plausible but not be faithful: sparkle patterns get invented, and skin under sheer fabric gets invented. The 3D route would need specialised shading for glints and transparency. Neither has been quantified (see Gaps), so these garments are candidates for "styling preview only" labelling.

### Gaps
- No quantitative study was found of try-on quality by material (sequins, sheer, lace, satin, velvet, metallic, leather).
- No try-on-specific relighting or illumination-harmonization benchmark was found.
- No data was found on how try-on models handle transparency, including whether they fabricate skin under sheer fabric, which also raises consent and modesty issues.

## 6. Real-time mirror pipeline budget (capture → pose/segmentation → simulation/rendering or generation → display), 2026 hardware, and AR SDKs

### Takeaway
The sourced 2026 numbers support three real-time configurations:
- **A classical/3D AR pipeline:** body tracking plus a simulated 3D garment, as in Snap's Lens Studio cloth try-on. It runs at full frame rate but looks game-like.
- **An asynchronous generative mirror on one 16 GB consumer GPU:** a new photoreal keyframe every 0.4–0.5 s, warped to about 25 fps at 720p.
- **Streaming video diffusion or a cloud real-time model:** about 22 fps after a 1.6 s start at 512×384, or about 30 fps at 720p for $0.02 per second plus network.

No try-on benchmarks were found for RTX 50-series, RTX PRO Blackwell, Jetson Thor or Apple silicon.

### Cited Findings
- **Snap Garment Transfer (Lens Studio).** It renders a 2D image of an upper-body garment onto a live person. It was released in 2022 and later improved for quality, stability and neckline support (coats, blazers, hoodies). Its run mode adapts to the device, falling back from full real time when hardware is weaker. It supports only one person, and its output is drawn on top, hiding any earlier effects — [Snap AR blog](https://ar.snap.com/blog/lens-studio-5.0.17); [Snap developer docs](https://developers.snap.com/lens-studio/features/try-on/garment-transfer); [Snap docs template](https://docs.snap.com/lens-studio/references/templates/object/Try-On/garment-transfer)
- **Snap Clothing Try-On** uses 3D Body Mesh, Body Tracking and a Cloth Simulation component "to drape digital garments over a user in real time" — [Snap AR e-commerce](https://ar.snap.com/blog/ar-virtual-try-on-ecommerce-lens-studio)
- DRESSX has offered real-time AR try-on of 3D garments on phones since 2021 — [Wikipedia: DRESSX](https://en.wikipedia.org/wiki/DRESSX)
- **Generative timings (see section 3):**
  - RTX 4080: 10–15 camera frames per diffusion result at 384×512; keyframes every 370–490 ms; about 25 FPS display at 720p — [LiveMirror](https://arxiv.org/abs/2611.30461)
  - LiveVVT: 1.56 s to the first chunk, then 22.39 FPS — [LiveVVT](https://arxiv.org/abs/2608.26714)
  - StreamDiffusionV2: 61.57 FPS at 512×512 with one step — [MLSys 2026](https://proceedings.mlsys.org/paper_files/paper/2026/file/698cfaf72a208aef2e78bcac55b74328-Paper-Conference.pdf)
  - Decart: 30 fps at 720p in the cloud — [AlphaSignal](https://alphasignal.ai/news/decart-s-lucy-2-6-stops-ai-video-faces-and-clothes-from-drifting)
- **On-device:** Mobile-VTON produces 1024×768 still try-ons fully offline on-device (latency not retrieved) — [arXiv 2603.00947](https://arxiv.org/pdf/2603.00947)
- **Physics timings:** cloth simulation takes about 1 ms per frame (RTX A6000, HyperBones) or about 52 ms per frame with collision handling (RTX 4090, ClothTransformer) — [HyperBones](https://arxiv.org/pdf/2605.20460); [ClothTransformer](https://arxiv.org/html/2605.27852)
- **Vendor caution:** a 30 fps model target "does not guarantee 30 fps delivery" once capture, networking, inference and playback are included — [AlphaSignal](https://alphasignal.ai/news/decart-s-lucy-2-6-stops-ai-video-faces-and-clothes-from-drifting)
- **A 2026 public 3D virtual-mirror system** personalizes the digital human's gender and body proportions to each user before the interaction starts ("digital twin") — [Beyond the Mirror (arXiv 2608.23345)](https://arxiv.org/pdf/2608.23345)

### Inferences
- **Indicative budget, built from the sourced pieces:**
  - **3D/AR path:** cloth network about 1–5 ms per garment, plus about 30 ms for collisions when layering, plus real-time rendering. 30 fps is reachable, and 60 fps is plausible for a single, non-layered garment.
  - **Generative path:** display at 25–30 fps through warping, with garment appearance refreshed every 0.37–0.49 s on an RTX 4080-class card.
  - Capture, pose and segmentation, and display latency were not sourced (see Gaps).
- **On-prem hardware.** An in-home workstation GPU (RTX 5090 or RTX PRO Blackwell class) is consistent with a premium price point and avoids streaming the client's body to a cloud. LiveMirror shows 16 GB is a workable minimum. Newer GPUs should shorten keyframe latency, but no sourced evidence shows freshly generated 4K photoreal output every frame at 60 fps on any 2026 hardware.
- **Realism compared with offline diffusion.** Snap's garment transfer is limited to 2D, upper-body, single-person use, and its 3D cloth path depends on asset quality. Neither has published realism comparisons with offline diffusion output. Judging from the sources, the offline generative stills in section 1 are the photorealism ceiling and real-time AR is a clear step below. This is an inference; no measured comparison was found.

### Gaps
- No sourced try-on benchmarks for NVIDIA RTX 50-series, RTX PRO Blackwell, Jetson Thor or Apple silicon. From prior knowledge (unverified): the RTX 5090 has 32 GB, the RTX PRO 6000 Blackwell has 96 GB, and the Jetson Thor developer kit launched in 2025 with 128 GB of unified memory.
- No sourced latencies for pose estimation or segmentation (MediaPipe, RTMPose, SAM 2), for camera capture, or for display. No research was found on how much latency people tolerate in a "mirror" (they compare it against a real mirror's zero lag).
- Specs and realism of Perfect Corp, Zero10, FXMirror, MemoMi and other AR-mirror vendors, and Snap Camera Kit's 2025–26 garment try-on updates (Snap mentions "Garment Transfer 2.0" and "Garment Generation" without detail), were not retrieved because the search budget ran out.

## 7. Hybrid architecture options (real-time preview plus high-quality generative lookbook and videos)

### Takeaway
No source prescribes a reference architecture, but the strongest 2026 systems are already hybrids:
- LiveMirror separates a slow generative keyframe loop from a fast classical warp loop.
- LiveVVT keeps a persistent appearance memory.
- Zalando uses a measurement-driven 3D avatar for fit and a generative avatar for styling.
- Snap offers both ML 2D garment transfer and 3D cloth simulation.
- FitVTON trains a generative model on physics-simulated try-on data.
- Doppl turns a still try-on into a video.

The evidence supports promising three separate things: a responsive live preview; high-quality, human-checked generative stills and short videos; and a separate, clearly qualified fit indicator.

### Cited Findings
- LiveMirror's asynchronous keyframes, optical-flow warping of each displayed frame, and cross-faded keyframe replacement — [LiveMirror (arXiv 2611.30461)](https://arxiv.org/abs/2611.30461); [DevFeed](https://devfeed.tech/articles/livemirror-real-time-diffusion-virtual-try-on-on-a-consumer-gpu-and-its-self-supervised-adaptation-to-indian-ethnic-wear-151139)
- LiveVVT's recurrent temporal memory plus persistent global appearance memory — [LiveVVT (arXiv 2608.26714)](https://arxiv.org/abs/2608.26714)
- Zalando's 3D-avatar size comparison alongside its AI-avatar "Style It" — [Zalando](https://corporate.zalando.com/en/node/11013); [Zalando strategy](https://corporate.zalando.com/en/node/10800)
- Snap's two paths: Garment Transfer (2D ML) and Clothing Try-On (3D body mesh plus cloth simulation) — [Snap docs](https://developers.snap.com/lens-studio/features/try-on/garment-transfer); [Snap AR e-commerce](https://ar.snap.com/blog/ar-virtual-try-on-ecommerce-lens-studio)
- FitVTON is "a fit-aware virtual try-on flow-matching model trained on GarmentCodeVTONDataset" (simulated triplets) — [FitVTON GitHub](https://github.com/ZenoNing/FitVTON)
- Doppl animates still try-ons into videos — [Google blog](https://blog.google/technology/google-labs/doppl/)
- A garment-fidelity assessor used as a reinforcement-learning reward to fine-tune an image editor (Qwen-Image-Edit) — [arXiv 2608.29804](https://arxiv.org/abs/2608.29804)
- Composing Gaussian avatars with garments: Gaussian Wardrobe — [arXiv 2603.04290](https://arxiv.org/pdf/2603.04290); AvatarMix — [arXiv 2606.03506](https://arxiv.org/pdf/2606.03506); simulation-ready avatars from a single camera — [arXiv 2610.34223](https://arxiv.org/pdf/2610.34223)
- Per-domain adaptation is cheap: attention-only fine-tuning of CatVTON took 3.2 GPU-hours — [LiveMirror](https://arxiv.org/abs/2611.30461)

### Inferences
- **A tiering that can be promised honestly, synthesised from the evidence above:**
  - **Live mirror ("live styling preview").** A 3D avatar and cloth model at 30 fps or more, or an asynchronous generative mirror with appearance refreshed about 2–3 times per second. Coach the client to pose slowly, and expect lag on fast motion.
  - **Lookbook stills ("photoreal looks").** Generative try-on through APIs at $0.06–0.075 per image and seconds per image, or a fine-tuned on-prem open model. Human QA covers logos, prints and garment type.
  - **Short videos ("see it move").** Image-to-video in the style of Doppl, rendered offline. Cost and time were not sourced.
  - **Fit check ("does it still fit?").** Measurement trend plus garment measurements, optionally plus physics simulation, shown as an explicit three-level indicator with a confidence level. It should never be implied by a photoreal render.
- **Using the digitized wardrobe.** Each client's wardrobe works as a closed, fixed set of garments, so each garment can carry a cached multi-view appearance (similar to LiveVVT's persistent appearance memory) and per-garment or per-client fine-tuning. LiveMirror's 3.2 GPU-hour adaptation suggests this is cheap.
- **Privacy argues for local generation.** The live loop should run on-prem. Cloud APIs can be reserved for offline lookbook renders, with consent.

### Gaps
- No practitioner or vendor white paper was found that recommends a specific hybrid of AR and generative try-on.
- No data was found on the cost or time to fine-tune per client or per garment beyond LiveMirror's 3.2 GPU-hours, or on whether this improves fidelity for luxury items.

## 8. Evidence on perceived realism, uncanny valley and trust

### Takeaway
Survey studies consistently link perceived realism to trust, usefulness and purchase intention. But the effect of try-on on purchase intention appears to run through perceived product fit. No study was found that tests the uncanny valley directly with try-on avatars or mirrors. A 2026 preprint describes an "avatar fidelity paradox," in which high realism can backfire on public displays. Real deployments focused on fit (Zalando: up to 40% fewer returns in pilots) show the commercial value of fit information, and FitVTON shows that photoreal output can imply a fit that is not there.

### Cited Findings
- An extended technology-acceptance study found that perceived realism significantly influences perceived usefulness and trust, and that attitude and trust significantly influence purchase intention — [IJEBAM](https://journal.seb.co.id/ijebam/article/view/181)
- A survey of 400 buyers of AR-AI makeup try-on found that technological realism (β=0.333, p<0.001), lifestyle compatibility (β=0.329), engagement and satisfaction (β=0.184) and social influence (β=0.156) raised purchase intention. Ease of use had a negative effect (β=−0.072, p<0.05), and trust and transparency had no significant effect — [TCI Thai Journal (journalcim)](https://so03.tci-thaijo.org/index.php/journalcim/article/view/287491)
- A conceptual paper argues that the effect of virtual try-on on purchase intention is inconsistent across studies and is "fully mediated by perceived product fit" — [PMR v7i2](https://reference-global.com/download/article/10.4038/pmr.v7i2.91.pdf)
- A systematic review covers how the uncanny valley affects trust in human-agent interaction. Its evidence comes from virtual agents and influencers, not try-on, so it is indirect — [arXiv 2505.05543](https://arxiv.org/pdf/2505.05543)
- **"Avatar fidelity paradox" (2026 preprint).** In e-commerce, realistic avatars can help trust and purchase intention, but on public displays "high visual realism can be a double-edged sword." Study 2 crossed physical exposure with identity exposure in a 2×2 design. The participant numbers and results were not retrieved — [Beyond the Mirror (arXiv 2608.23345)](https://arxiv.org/pdf/2608.23345)
- Other studies: AI-powered try-on and impulsive buying, moderated by brand trust — [ResearchGate](https://www.researchgate.net/publication/390065226_The_Impact_of_AI-Powered_Try-On_Technology_on_Online_Consumers'_Impulsive_Buying_Intention_The_Moderating_Role_of_Brand_Trust); virtual try-on features and purchase intention in online apparel — [IJABMR](https://ejournal.svgacademy.org/index.php/ijabmr/article/view/332)
- Zalando's fit-focused pilots cut returns by up to 40% (self-reported) — [Zalando](https://corporate.zalando.com/en/node/11013). Amazon is replacing "Try Before You Buy" with AI fit tools — [TechRadar](https://techradar.com/computing/artificial-intelligence/amazon-thinks-ai-helping-you-buy-clothes-is-better-than-you-sending-back-whatever-doesnt-fit)
- Photoreal generative try-on produces a "neutral fit" regardless of size — [FitVTON](https://arxiv.org/html/2606.12012v1). Lucy 2.6 was marketed as stopping AI-video faces and clothes from "drifting," which implies that identity and garment drift is a known problem in live generative video — [AlphaSignal](https://alphasignal.ai/news/decart-s-lucy-2-6-stops-ai-video-faces-and-clothes-from-drifting)

### Inferences
- **The main trust risk for a luxury service is a credibility gap, not low realism.** A render that looks real but silently encodes the wrong fit, or a subtly altered logo, can damage the client's trust in the whole service once they put the real garment on. Labelling outputs ("styling preview" vs "fit check") and showing fit separately with its confidence should protect trust better than chasing more realism.
- **Uncanny-valley risk is probably highest in live generative output,** where temporal flicker, identity drift or lagging garments are visible. The polished, QA'd stills and videos should be the "wow" moment, with the live mirror positioned as exploration.
- **Private setting.** A home mirror removes the public-exposure side of the "fidelity paradox." Body-image sensitivity remains: a highly realistic body that is subtly wrong (slimmed, reshaped, or skin altered under sheer fabric) is likely to cause discomfort, which argues for preserving body shape conservatively.

### Gaps
- No study was found that directly manipulates try-on or mirror realism and measures eeriness, trust and purchase or keep decisions together.
- No studies were found with high-net-worth or luxury customers, or of trust in try-on of the client's own (already owned) garments rather than products for sale.
- No research was found on acceptable latency or lag for a mirror-like try-on display.
- The full results of the "Beyond the Mirror" study were not retrieved.
