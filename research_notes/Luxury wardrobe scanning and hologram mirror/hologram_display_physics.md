# Hologram & 3D Display Physics for a Home "Try-On Mirror" (state of technology, late 2026)

> **Research-status note (read first).** Research date: 2026-11-29. The in-session web-search budget ran out after the first round of queries (shared limit across all agents), and WebFetch was blocked by the session's network allowlist for every host tried (hp.com, lookingglassfactory.com, lightfieldlab.com, cg.cs.tu-dortmund.de). Source labels used below:
> - **[S]** = confirmed in an in-session web-search result summary (the page itself was not fetched).
> - **[P]** = a real primary source (peer-reviewed paper or official release) cited from the researcher's prior knowledge (training data to mid-2026). The DOI/URL is believed correct but was **not re-fetched this session**. Treat exact figures marked [P] as "verify before publishing".
> - Calculations are the researcher's own, worked from first principles and checked numerically (Python). Assumptions are stated inline.
> - Product prices and statuses that could not be verified are in the **Gaps** subsections, marked UNVERIFIED.

## 1. True hologram vs. marketing "hologram", and why no free-floating image can hang in empty air

### Takeaway
A true hologram is a recorded or computed interference pattern that diffracts light to rebuild the original object's wavefront, so it gives every depth cue (focus, vergence, motion parallax). Even so, it can only be seen by looking *through* the hologram's aperture. Nearly every commercial "hologram" (Pepper's-ghost foils, LED fans, lit display boxes, light-field screens) is a 2D or ray-based display that does no wavefront reconstruction. No optic can make an image visible from all directions in empty air: light has to travel from the apparent image point to the eye, so along every line of sight either something physical sits at the image point (a volumetric display) or a light-emitting or light-redirecting element sits behind it.

### Cited Findings
- Holography (Gabor, 1948) records the interference between an object wave and a coherent reference wave. Lighting the recording diffracts light that reconstructs the object wave's amplitude **and phase**, which is why a hologram gives true depth — [Gabor, Nature 161, 777 (1948)](https://doi.org/10.1038/161777a0) [P].
- Smalley et al. (BYU) name the fundamental limit **"clipping"**. Any display that "modulate[s] light at a two-dimensional surface with an edge boundary" can only show image points along lines of sight that hit the display surface. Their list: "holographic displays, nanophotonic arrays, plasmonic displays, lenticular or lenslet displays and all technologies in which the light scattering surface and the image point are physically separate". Free-space volumetric displays instead make image points "visible from almost any direction" — [Smalley et al., "A photophoretic-trap volumetric display", Nature 553, 486 (2018)](https://doi.org/10.1038/nature25176) [P].
- Pepper's ghost is a 19th-century stage illusion: an angled sheet of glass or foil reflects a hidden, brightly lit figure. It underlies most concert and stage "holograms", such as the 2012 Coachella "Tupac hologram" — [Wikipedia: Pepper's ghost](https://en.wikipedia.org/wiki/Pepper%27s_ghost) [P].
- Aerial imaging by retro-reflection (AIRR) uses a beam splitter plus a retroreflector to form a *real* image in mid-air — [Yamamoto, Tomiyama & Suyama, Opt. Express 22, 26919 (2014)](https://doi.org/10.1364/OE.22.026919) [P].

### Inferences
- **Why a free-floating, all-angle image is impossible (ray argument).** In free space light travels in straight lines, and radiance is conserved along a ray. For an eye at E to see a bright point at P in empty air, light must leave P heading toward E. With no matter at P, that light can only be light that was already travelling along the line E→P from *beyond* P. So a source or optic (screen, lens, mirror, hologram, retroreflector) must sit on the extension of line EP behind P. For a viewer at the side or behind, that extension hits an empty wall, so the image disappears. That is the "Princess Leia" impossibility and Smalley's "clipping".
- **Viewing cone of a real (floating) image.** If an optic of width *W* forms a real image point at distance *z* in front of itself, the point is visible only within a half-angle of atan(W/2z), mirrored through the point. Worked example: a 1 m wide aerial plate imaging a point 0.5 m in front gives ±45°. At 1.0 m in front it gives ±26.6°. From 90° to the side, or from behind, the point is invisible, and the figure is cut off wherever the line of sight misses the plate.
- **Only two ways to get "visible from everywhere":** (a) put light-scattering matter at the image points (volumetric displays: trapped particles, plasma, fog, spinning screens; see §3), or (b) surround the viewing volume with display apertures (cylindrical or tabletop light-field arrays). Neither works for a photoreal, opaque, life-size person in a home (§3, §5).
- **Static vs. dynamic holograms.** Two recording beams at angle α make fringes of period Λ = λ/(2 sin(α/2)): 0.532 µm at α = 60° and 0.376 µm at α = 90°, for λ = 532 nm. Holographic film resolves these easily (>3,000 line pairs/mm), so a static film hologram silently stores ~10^12–10^13 "pixels" per m². That is why large, wide-angle *static* holograms exist, while *video* holograms do not (§2).
- **Marketing taxonomy for the product team.**

| What it is sold as | What it physically is | Depth cues delivered |
|---|---|---|
| "Hologram" stage or box (Pepper's ghost, Proto, Holobox, ARHT) | 2D video reflected by a foil, or shown on a panel in a lit cabinet | None within the figure. The depth illusion comes from context, a black background and shadows |
| "3D hologram fan" (HYPERVSN) | Spinning LED blades (persistence of vision) | None (2D) |
| "Holographic display" (Looking Glass, Light Field Lab) or "3D light field display" (Google Beam / HP Dimension) | Ray-based light field / autostereoscopic | Stereo + motion parallax. Focus cues usually absent |
| Aerial / floating image (ASKA3D, AIRR) | Real image re-imaged in mid-air | Floating position. 2D source gives a 2D image |
| Volumetric (optical/acoustic trap, plasma, swept screen) | Light-emitting points in space | Full 360°, but translucent, small, no occlusion |
| True (CG) holography | Wavefront reconstruction by diffraction | All cues, within the display aperture |

### Gaps
- None material for the physics. The [P] citations were not re-fetched this session.

## 2. Computer-generated holography (CGH) limits: worked numbers for a life-size holographic mirror; state of SLMs and 2025–2026 research

### Takeaway
To diffract light over ±30°, a hologram's pixel pitch must be about one wavelength (≤0.45 µm for blue). A 1 m × 2 m full-parallax holographic display therefore needs **~5–10 × 10^12 pixels**. That is roughly 150,000–300,000 8K panels, or ~1 million of today's best ~10 MP phase SLMs. At 60 Hz in colour it needs **~11–14 Pb/s** of data (~30 TB per frame). Physics allows it, but it is 5–6 orders of magnitude beyond 2026 hardware. Restricting the viewing zone to eye-tracked, pupil-sized windows cuts the requirement to ~0.44 GP, but that is still research, needs meter-scale coherent optics, and serves one viewer. All 2025–2026 holography progress (Stanford, Meta, NVIDIA, Swave, VividQ) targets **near-eye** displays (glasses and HUDs), whose étendue need is ~10^9. No life-size holographic display is on any credible roadmap.

### Cited Findings
- Review: in holographic displays the SLM's pixel pitch sets the maximum diffraction angle, and the product of field of view and eyebox (étendue) is capped by the SLM's space-bandwidth product, i.e. its pixel count. This "étendue limit" is the central obstacle — [Chang, Bang, Wetzstein, Lee & Gao, "Toward the next-generation VR/AR optics: a review of holographic near-eye displays from a human-centric perspective", Optica 7, 1563 (2020)](https://doi.org/10.1364/OPTICA.406004) [P].
- Prior attempts at larger or real-time holographic video, all small or slow:
  - Anisotropic leaky-mode modulator for holographic video (MIT/BYU) — [Smalley et al., Nature 498, 313 (2013)](https://doi.org/10.1038/nature12217) [P].
  - Updatable photorefractive-polymer holographic 3D telepresence that refreshes about every two seconds — [Blanche et al., Nature 468, 80 (2010)](https://doi.org/10.1038/nature09521) [P].
- Algorithms:
  - "Tensor holography": a neural network that synthesises photorealistic colour 3D holograms from RGB-D input in real time on a consumer GPU (MIT) — [Shi et al., Nature 591, 234 (2021)](https://doi.org/10.1038/s41586-020-03152-0) [P].
  - Camera-in-the-loop "neural holography" (Stanford, Wetzstein lab) — [Peng et al., ACM TOG 39(6), 2020](https://doi.org/10.1145/3414685.3417802) [P].
- Near-eye hardware:
  - Full-colour 3D holographic AR in a glasses-like form factor using inverse-designed metasurface waveguides plus AI-driven CGH (Stanford-led) — [Gopakumar et al., Nature 629, 791 (2024)](https://doi.org/10.1038/s41586-024-07386-0) [P].
  - "Holographic Glasses for Virtual Reality" (NVIDIA + Stanford): a millimetre-thin holographic VR optical stack — [Kim et al., SIGGRAPH 2022](https://doi.org/10.1145/3528233.3530739) [P].
  - Waveguide holography for 3D AR glasses (Meta Reality Labs with Seoul National University) — [Jang et al., Nat. Commun. 15, 66 (2024)](https://doi.org/10.1038/s41467-023-44032-1) [P].
  - The Stanford Computational Imaging Lab's 2025 work extends this line ("synthetic-aperture waveguide holography" for larger étendue, reported in Nature Photonics 2025) — [Stanford Computational Imaging Lab](https://www.computationalimaging.org/) [P; details not verified].
- **Swave Photonics (Belgium):**
  - Its HXR spatial light modulator was named a **CES 2026 Innovation Awards honoree** (XR & Spatial Computing). The listing slug reads "Holographic Extended Reality Onyx Spatial Light Modulator". Swave announced the honour in November 2025. It was also a CES 2025 honoree for the HXR platform — [CES 2026 listing](https://www.ces.tech/ces-innovation-awards/2026/holographic-extended-reality-onyx-spatial-light-modulator/); [BusinessWire, Nov 2025](https://www.businesswire.com/news/home/20251105283360/en); [CES 2025 listing](https://www.ces.tech/ces-innovation-awards/2025/holographic-extended-reality-hxr-platform/) [S].
  - Swave calls HXR the first SLM designed specifically for digital holography and says a full-colour HXR display will provide **"up to 64 gigapixels"** with minimal light loss. It targets AI-powered AR smartglasses and HUDs — [CES 2026 listing](https://www.ces.tech/ces-innovation-awards/2026/holographic-extended-reality-onyx-spatial-light-modulator/) [S].
  - Funding: a €27M Series A (announced Jan 2025), later topped up with an additional ~€6M — [Optica OPN, Jan 2025](https://www.optica-opn.org/home/industry/2025/january/swave_lands_series_a_funding/); [BusinessWire 2025](https://www.businesswire.com/news/home/20250625489346/en) [S]. Which release carries the follow-on figure was not confirmed.
  - Swave was taking orders for HXR development kits (2024 release) — [BusinessWire 2024](https://www.businesswire.com/news/home/20240425346947/en) [S].
  - An executive estimated consumer availability "as early as 2026". This was an estimate, and no 2026 consumer launch was found — [Yahoo Tech / Digital Trends](https://tech.yahoo.com/computing/articles/breakthrough-holographic-display-could-ar-000014340.html) [S].
- **VividQ (UK, CGH software and hardware):**
  - In March 2025 it showed Call of Duty: Modern Warfare II running on its holographic display, which it claims removes the vergence–accommodation conflict — [BusinessWire, Mar 2025](https://www.businesswire.com/news/home/20250325809876/en/VividQ-Unveils-World-First-3D-Holographic-Gaming-Experience-With-Call-of-Duty) [S].
  - An additional $7.5M Series A brought its total funding above $30M. The round's date was not given in the search result — [Photonics.com](https://photonics.com/Articles/VividQ_Secures_75M_to_Commercialize_Holographi/a70257) [S].
  - A November 2025 CEO interview: "We want holographic display to be the standard technology across all devices" — [Pulse 2.0](https://pulse2.com/vividq-profile-darran-milne-interview/amp/) [S].
  - **No 2026 VividQ news was found** [S].

### Inferences

**(a) Grating equation / maximum diffraction angle.** A pixelated hologram with pitch *p* can show spatial frequencies up to the Nyquist limit 1/(2p). The grating equation then gives a maximum half-angle **θmax = arcsin(λ / 2p)**.

| Pitch *p* | Typical device class | θmax blue 450 nm | green 532 nm | red 633 nm |
|---|---|---|---|---|
| 12.5 µm | older large-pixel LCoS SLM | 1.03° | 1.22° | 1.45° |
| 8 µm | HD (1920×1080) LCoS SLM | 1.61° | 1.91° | 2.27° |
| 3.74 µm | 4K / ~10 MP LCoS SLM (Holoeye GAEA-2 class; spec UNVERIFIED, see Gaps) | 3.45° | 4.08° | 4.85° |
| 1.0 µm | research | 13.0° | 15.4° | 18.5° |
| 0.5 µm | — | 26.7° | 32.1° | 39.3° |
| 0.45 µm | — | **30.0°** | 36.2° | 44.7° |

Inverting gives the pitch needed for ±θ, p = λ/(2 sin θ):

| Viewing half-angle | Blue | Green | Red |
|---|---|---|---|
| ±5° | 2.58 µm | 3.05 µm | 3.63 µm |
| ±15° | 0.87 µm | 1.03 µm | 1.22 µm |
| **±30°** | **0.45 µm** | 0.53 µm | 0.63 µm |
| ±60° | 0.26 µm | 0.31 µm | 0.37 µm |
| ±90° (hemisphere) | 0.225 µm | 0.266 µm | 0.316 µm |

Blue (the shortest wavelength) is the binding constraint for colour.

**(b) Life-size pixel count (1 m × 2 m, full parallax).** N = (W/p)(H/p).

| Pitch | Pixels | Multiple of an 8K panel (33.2 MP) | Multiple of a 10.25 MP SLM |
|---|---|---|---|
| **0.45 µm (±30° blue)** | 2.22×10^6 × 4.44×10^6 = **9.9×10^12** | **~298,000×** | ~964,000× |
| 0.5 µm | 8.0×10^12 | ~241,000× | ~780,000× |
| 0.633 µm (±30° red only) | 5.0×10^12 | ~150,000× | — |
| 1 µm (±13° blue) | 2.0×10^12 | ~60,000× | — |
| 3.74 µm (today's SLM pitch, ±3.5° blue) | 1.4×10^11 | ~4,300× | — |

A "mirror-equivalent" half-size aperture of 0.6 m × 1.0 m (see §6: your reflection occupies half your height on the glass) still needs 3.0×10^12 pixels at 0.45 µm (~89,000× 8K).

**(c) Étendue / space-bandwidth product (SBP) check.** Étendue G = π·A·sin²θ = π × 2 m² × 0.25 = **1.57 m²·sr**. The number of independent degrees of freedom is SBP = (2W sinθ/λ)(2H sinθ/λ) = 9.9×10^12 (blue), 7.1×10^12 (green), 5.0×10^12 (red). This equals the Nyquist pixel count, so no lens trick avoids it. Optics can trade image size for angle, but cannot create degrees of freedom.

**(d) What today's SLM gives if magnified to life size.** A 4160-pixel × 3.74 µm SLM is 15.56 mm wide, with θ = 4.08° (green). Magnifying it 64.3× to 1 m width divides sin θ by 64.3, giving θ' = 0.063°. The viewing window is then **3.3 mm wide at 1.5 m and 4.4 mm at 2 m**: one eye's pupil can see it, two eyes cannot. That is the étendue limit in one picture.

**(e) Data rate and compute at 60 Hz in colour** (9.9×10^12 pixels, 8-bit phase, 3 colours):
- 9.9×10^12 × 3 × 8 × 60 = **1.42×10^16 bit/s ≈ 14.2 Pb/s**, about **29.6 TB per frame**.
- That is ~296,000 HDMI 2.1 links (48 Gb/s), ~178,000 DisplayPort 2.1 UHBR20 links (80 Gb/s), or ~238,000× uncompressed 8K60 10-bit RGB (59.7 Gb/s).
- At 0.5 µm pitch: 11.5 Pb/s.
- Compute, order of magnitude: angular-spectrum propagation takes ~2 FFTs per depth plane at ≈5·N·log2N flops each. For N ≈ 10^13 that is ~4.3×10^15 flop per plane per colour, ≈ **0.8 EFLOP/s** for a single depth plane at 60 Hz, and ~40 EFLOP/s for a 50-layer scene. That is comparable to, or beyond, the whole #1 supercomputer (~1.7 EFLOP/s FP64 HPL; El Capitan, TOP500 Nov 2024 [P]).

**(f) Ways to shrink the requirement.**
- *Horizontal-parallax-only (HPO):* fine pitch horizontally only. Vertical rows at 1 arcmin from 1.5 m are 0.436 mm, so 4,584 rows. Total ≈ **1.0×10^10 pixels (~307× 8K)** and ~14.7 Tb/s. That is still far beyond any panel, and it loses vertical parallax and vertical focus cues.
- *Field-lens convergence:* aim every pixel's diffraction cone at a 0.5 m wide viewing zone at 1.5 m, which needs ±9.5°. Pitch is then 1.37 µm and N ≈ **1.1×10^12** (~32,000× 8K).
- *Eye-tracked "viewing-window" holography* (the sub-hologram concept associated with SeeReal Technologies; status UNVERIFIED): only reconstruct into a ~10 mm window steered onto each tracked pupil, which needs ±0.19° at 1.5 m. Pitch is then 67.5 µm, N ≈ **4.4×10^8 (~13× 8K)**, and data ≈ 1.26 Tb/s for two eyes. The pixel count becomes conceivable, but it still needs:
  - a large-area *phase* modulator (large LCD panels are amplitude-only);
  - coherent (laser) illumination across ~2 m² with a meter-scale field lens or holographic optical element, plus speckle and eye-safety handling;
  - fast beam steering and per-eye time multiplexing;
  - and it serves exactly one viewer.

**(g) Reading vendor claims.** Swave's "64 gigapixels" spread over 2 m² is an equivalent pitch of 5.6 µm, giving only **±2.7°** (green). That is ~154× short of a ±30° life-size display. A near-eye display needs only ~10^9 (10 mm eyebox × ±50° FOV gives SBP ≈ 9.4×10^8), so 64 GP is ample for glasses. This confirms that Swave/VividQ-class technology is a glasses/HUD play, not a mirror play.

**(h) Feasibility verdict.** Physically permitted, but practically impossible at life size with wide-angle, multi-viewer viewing in 2026. The gaps are ~10^5–10^6× in pixel count and ~10^5× in bandwidth. Optimistically, a near-eye holographic AR product could appear later this decade; a life-size holographic "mirror" is speculative on any product horizon.

### Gaps
- Commercial SLM specs could not be verified in-session. Prior-knowledge values, UNVERIFIED: Holoeye GAEA-2 is 4160×2464 at 3.74 µm (~10 MP, phase-only LCoS). Other 4K LCoS parts are ~3.7 µm. TI's phase light modulator (MEMS) has ~10 µm-class pixels.
- Swave's actual pixel pitch (marketed as sub-micron) and its 2026 shipment status were not found.
- VividQ's claim (seen in search summaries) that "six global OEMs including JVCKenwood" use its technology could not be tied to a dated primary source.
- Specifics of Meta's and NVIDIA's 2025–2026 holographic near-eye prototypes, and of the Stanford 2025 Nature Photonics paper, were not verified this session.
- SeeReal Technologies' current status is unknown.

## 3. Volumetric displays (optical trap, acoustic trap, femtosecond plasma, swept volume, fog)

### Takeaway
Volumetric displays really can be seen from all around, because matter sits at the image points. But a single scanned point must trace the whole image within ~0.1 s, which limits images to millimetres–centimetres. A life-size person would need scanning speeds of **~20–60 km/s**, against the 3.75–8.75 m/s demonstrated. The voxels are emissive and translucent, so they cannot render opaque, occluding, photoreal fabric. Swept-screen and fog displays are bigger but low-resolution, translucent, mechanically or environmentally awkward, and not photoreal.

### Cited Findings
- **Optical Trap Display (BYU):** a cellulose particle is held in a photophoretic optical trap and scanned through the volume while lit with red, green and blue lasers. Persistence of vision produces full-colour free-space images with "ten-micrometre image points", including "wrap-around" geometries that holograms and light fields cannot produce. The demonstrated images were small (millimetre-to-centimetre scale) — [Smalley et al., Nature 553, 486 (2018)](https://doi.org/10.1038/nature25176) [P].
- **Multimodal Acoustic Trap Display (Sussex):** a single bead is levitated and moved by ultrasonic phased arrays and lit with RGB light. The same ultrasound also gives tactile and audible output. Particle speeds reach **8.75 m/s vertically and 3.75 m/s horizontally**; the display volume is tabletop scale — [Hirayama et al., Nature 575, 320 (2019)](https://doi.org/10.1038/s41586-019-1739-5) [P].
- **"Fairy Lights in Femtoseconds":** focused femtosecond laser pulses create touchable plasma voxels in air, in a volume of roughly a cubic centimetre — Ochiai et al., ACM Transactions on Graphics 35(2), 2016 [P; DOI not verified, so no link given].
- The search results surfaced no newer large-scale volumetric results (2024–2026).

### Inferences
- **Scanning-speed scaling for a life-size person.**
  - A clothed body's visible surface is ≈2 m². At 1 mm voxel spacing that is ≈2×10^6 surface voxels.
  - One scanner must visit them all each frame, a path of ≈2 km per frame.
  - At 10 Hz that is **20 km/s**; at 30 Hz, **60 km/s**.
  - The best demonstrated acoustic trap is 8.75 m/s, ~2,300–6,900× too slow.
  - A thousand parallel traps would still fall short, and each needs its own focus and steering.
- **No occlusion or black.** Voxels add light. They cannot block light from voxels behind them or show dark fabric against a lit room, so images look like glowing translucent wireframes or point clouds. A try-on needs opaque, textured, correctly shaded cloth.
- **Safety and practicality.** Plasma voxels need high-peak-power (Class 4) pulsed lasers, which raise eye-hazard, ozone and audible-crackle issues. Acoustic traps need high-intensity 40 kHz-class ultrasound. Swept-volume displays need a fast-moving screen in an enclosure. None of this suits a luxury dressing room.
- **Fog / mist screens** are 2D projection surfaces (walk-through). They are low-contrast, need darkness, add humidity, and the image wavers with air currents. They are not 3D and not a mirror.

### Gaps
- Voxon Photonics (swept-volume): current products, volume size, price, and 2026 status UNVERIFIED. Prior knowledge: desktop volumes of ~tens of cm in a ~US$10k class product.
- Aerial Burton (Japan, nanosecond-laser plasma signage): specs and status UNVERIFIED.
- FogScreen and similar: status UNVERIFIED.
- BYU's post-2018 progress (multiple traps, larger images) not verified.

## 4. Aerial imaging (ASKA3D, AIRR) and Pepper's-ghost / "hologram box" products (Proto, ARHT, Holoconnects Holobox, HYPERVSN)

### Takeaway
Aerial-imaging optics (ASKA3D micro-mirror plates, AIRR retroreflector systems) really do form images floating in front of the hardware. But those images are only visible inside the cone of rays passing through the plate, they are as flat as the source display, and life-size versions are bulky. Pepper's-ghost rigs and "hologram boxes" show **2D video** with a context-driven depth illusion. LED-fan "holograms" are spinning 2D persistence-of-vision displays. All of these are "marketing holograms". At most they could present the client's pre-rendered avatar life-size to a group; none can be an interactive mirror without cameras feeding it, at which point it is just a digital mirror in a box (§7).

### Cited Findings
- AIRR (display + beam splitter + retroreflector) forms a real floating image at the position plane-symmetric to the source across the beam splitter. It was demonstrated for floating LED signage — [Yamamoto et al., Opt. Express 22, 26919 (2014)](https://doi.org/10.1364/OE.22.026919) [P].
- Pepper's ghost: an angled glass or foil reflects a hidden, brightly lit source, which appears as a virtual image behind the glass — [Wikipedia: Pepper's ghost](https://en.wikipedia.org/wiki/Pepper%27s_ghost) [P].
- **Looking Glass 86″ Hololuminescent Display (HLD)**, a thin alternative to hologram boxes: about **2 inches thick**, it produces "life-size holographic imagery with approximately **two feet of perceived depth**", and pre-orders are open — [Looking Glass 86″ HLD page](https://lookingglassfactory.com/86-hld); [Looking Glass blog: pre-orders open](https://blog.lookingglassfactory.com/introducing-the-86-hololuminescent-display-pre-orders-open-today/) [S]. No price or shipping date was found for the 86″.

### Inferences
- **Pepper's-ghost optics in numbers.** Uncoated glass (n = 1.5) at 45° reflects R_s ≈ 9.2% and R_p ≈ 0.85% (Fresnel equations), ≈**5% for unpolarised light** per surface. The hidden source must therefore be ~20× brighter than the desired image, and the background behind the glass must be dark.
  - The figure is a flat virtual image at one depth: binocular disparity and motion parallax say "flat plane at X".
  - The illusion depends on a black surround, matched lighting, and the absence of a visible frame.
  - The source must sit off-axis at the same optical distance as the image, so a life-size figure means a cabinet or stage roughly as deep as the image is tall when folded at 45°.
- **Hologram boxes** (cabinet + 2D panel or transparent screen + lit interior): the "3D" comes from filming people against black, physically lit interior surfaces, real floor shadows, and the image appearing inside a physical volume. There is no per-eye disparity within the figure. Upsides: glasses-free and multi-viewer.
- **Aerial plates (ASKA3D-type dihedral micro-mirror arrays).** Light from the source reflects twice off orthogonal micro-mirrors and re-converges at the plane-symmetric point, so image distance in front equals source distance behind.
  - Visibility is limited to the plate's ray cone (§1 formula). For a 0.5 m plate and an image 0.3 m out, that is ±40°.
  - Resolution is limited by the micro-mirror pitch, and stray single-reflection light causes ghost images.
  - Life size would need a ≥1 m × 2 m plate plus a source display as far behind it as the image is in front, so total depth ≈ 2× the floating distance.
- **LED-fan displays** (HYPERVSN-type): rotating LED bars sample the image in polar coordinates. They are 2D, have visible radial/flicker artifacts, and need guards because of the spinning blades. Not suited to a fashion mirror.

### Gaps
All UNVERIFIED (search budget exhausted). Prior-knowledge approximations only:
- **Proto:** Epic is a ~7 ft life-size cabinet, reportedly ~US$60k at earlier launch reporting; Proto M is a desktop unit at a few thousand USD; Luma is a newer format, price unknown.
- **ARHT Media (Capsule):** possible financial distress or restructuring, unconfirmed. Treat its current corporate status as unknown.
- **Holoconnects Holobox:** life-size cabinet, likely tens of thousands of USD/EUR; "Holobox Mini" exists.
- **HYPERVSN:** LED fans, ~US$1k–5k per unit class.
- **ASKA3D (Asukanet):** plate sizes up to roughly ~0.5 m class; prices unknown.
- **Looking Glass HLD:** how it works internally (described only as a "physical holographic volume layer" over a 2D panel) and whether the 86″ gives any motion parallax for the subject are unverified. The same applies to its prices.

## 5. Light-field and autostereoscopic displays (Looking Glass, Light Field Lab, Google Beam / HP Dimension, eye-tracked 3D monitors). Could any scale into a full-length "3D mirror"?

### Takeaway
Light-field and autostereoscopic displays are real and on sale, and they are the closest thing to a glasses-free 3D mirror. But physics forces a trade-off:
- **Multiview** panels (multiple viewers, no tracking) split the panel's pixels among views. A life-size 100-view panel at 4K per view needs ~830 MP, about 25× 8K. Super-multiview with focus cues needs ~6.5 GP.
- **Eye-tracked two-view** panels give full-quality stereo plus motion parallax, but for one viewer.

**HP Dimension with Google Beam** (65″, **US$24,999 plus a separately sold Beam license**, shipping from late 2025) proves the full stack exists commercially at near life size: an eye-tracked light-field panel, a multi-camera capture rig, and AI novel-view reconstruction. A portrait, full-length "3D mirror" variant is an engineering and cost problem, not a physics one. Looking Glass is alive in 2026 but has pivoted to its "Hololuminescent" line. Light Field Lab shows no evidence of volume shipments.

### Cited Findings
- **HP Dimension with Google Beam:**
  - Price **US$24,999**. The Google Beam license is sold separately and no public license price was found.
  - Shipping "late 2025" to the US, Canada, UK, France, Germany and Japan, with more markets planned.
  - 1:1 calls only at launch; works with Zoom Rooms and Google Meet.
  - The display is 65-inch.
  - Sources: [9to5Google](https://9to5google.com/2025/06/11/hp-dimension-with-google-beam/); [Tom's Guide](https://www.tomsguide.com/computing/video-conferencing/hp-unveils-its-65-inch-google-beam-display-heres-how-much-the-3d-video-conference-setup-costs); [Futurum Group ("$25K price tag")](https://futurumgroup.com/insights/can-hp-dimension-with-google-beam-justify-a-25k-price-tag-for-3d-collaboration/); [Notebookcheck (65-inch)](https://www.notebookcheck.net/HP-unveils-65-inch-display-for-3D-video-calling-with-Google-Beam.1035680.0.html) [S].
  - **No 2026 source confirmed actual delivery volumes or any price change** [S].
- **Project Starline (the research predecessor of Beam):** a head-tracked autostereoscopic (lenticular) display combined with several capture camera pods. It reconstructs the remote person in real time and renders new views for the viewer's tracked eye positions, restoring eye contact and life-size presence — [Lawrence et al., "Project Starline: A high-fidelity telepresence system", ACM TOG 40(6), 2021](https://doi.org/10.1145/3478513.3480490) [P].
- **Looking Glass Factory (status: active in 2026).**
  - Its Hololuminescent Display (HLD) line won the **SID 2026 Display of the Year** award (29 April 2026) — [Looking Glass blog](https://blog.lookingglassfactory.com/looking-glass-receives-sid-2026-display-of-the-year-award-for-hololuminescenttm-display-technology/) [S].
  - On 11 March 2026 it launched **"musubi"**, a consumer holographic photo/video frame — [Looking Glass blog](https://blog.lookingglassfactory.com/looking-glass-unveils-musubi-the-worlds-first-consumer-holographic-photo-and-video-frame/) [S].
  - The 16″ and 27″ HLDs "combine a physical holographic volume layer with a high-resolution display" — [HLD overview](https://lookingglassfactory.com/hld-overview) [S].
  - HLD monitors were reported as shipping from late 2025 — [Notebookcheck](https://www.notebookcheck.net/Razor-thin-HLD-monitors-launch-with-true-3D-presence-shipping-starts-late-2025.1117353.0.html) [S].
  - The 86″ HLD is ~2 in thick with ~2 ft of perceived depth — [86″ HLD](https://lookingglassfactory.com/86-hld) [S].
- **Light Field Lab (San Jose), "SolidLight".**
  - Product lines: SolidLight Surface, SolidLight Volumetric, and a SolidLight Platform/SDK.
  - Claimed densities: **up to 10 billion pixels/m²** for the holographic line and 100 million for Volumetric; each **28″ Surface panel contributes 2.5 billion pixels**.
  - Pre-orders opened in late 2024 with delivery planned for 2025.
  - Funding: a US$50M raise to manufacture; CB Insights lists ~US$85M total.
  - A profile updated July 2026 still described 2025 as the delivery target. **No confirmed 2026 deliveries were found.**
  - Sources: [GamesBeat (launch)](https://gamesbeat.com/light-field-lab-launches-solidlight-holographic-imagery-systems/); [GamesBeat ($50M)](https://gamesbeat.com/light-field-lab-raises-50m-to-manufacture-its-solidlight-holographic-displays/); [PR Newswire (2021 unveiling, older)](https://www.prnewswire.com/news-releases/light-field-lab-unveils-solidlight--the-highest-resolution-holographic-display-platform-ever-designed-301395002.html); [CB Insights](https://www.cbinsights.com/company/light-field-lab); [CO/AI](https://getcoai.com/news/light-field-lab-unveils-holographic-displays-that-dont-require-eyewear) [S]. The search tool flagged one October 2026-dated page as recycled 2025 news.

### Inferences
- **Pixel budgets for a life-size light-field "3D mirror"** (portrait, ~1 m × 2 m):

| Design | Views | Pixels | × 8K panel | Viewers / cues |
|---|---|---|---|---|
| Eye-tracked stereo (Beam / Odyssey-3D style), 4K per eye | 2 (steered) | 1.7×10^7 | 0.5× | 1 viewer; stereo + motion parallax; no focus cue |
| Multiview, HD per view, ~0.6° spacing (16 mm at 1.5 m) over ±30° | ~100 | 2.1×10^8 | 6.2× | Several viewers; low resolution |
| Multiview, 4K per view | ~100 | 8.3×10^8 | 25× | Several viewers |
| Super-multiview (≥2 views per pupil: 2 mm spacing at 1.5 m = 0.076°) over ±30°, 4K per view | ~785 | 6.5×10^9 | ~196× | Could drive accommodation; far beyond any panel |

- **Light Field Lab's "10 GP/m²" is ray-based, not pixel-holography.** 10^10 pixels/m² implies an effective pitch of ~10 µm. Read as a CGH, that diffracts only ±1.5° (532 nm), and it is ~500× fewer than the 4.9×10^12/m² a ±30° hologram needs. So SolidLight must be a dense light field of "hogels" (directional ray emitters). One 28″ panel (0.62 × 0.35 m, 2.5 GP) split into 60×60 ray directions at 1° spacing over ±30° yields only ~1,111 × 625 hogels (0.56 mm pitch). At 0.5° over ±45° it yields ~370 × 208 hogels (1.7 mm pitch). "Billions of pixels" become sub-megapixel spatial resolution once angular resolution is accounted for.
- **Scaling to full length.**
  - A portrait 85″ 16:9 panel is 1.06 × 1.88 m.
  - With an 8K panel and a two-view eye-tracked lenticular, each eye gets ~2,160 px across 1.06 m (≈0.49 mm/px, ~1.1 arcmin at 1.5 m). That is about the eye's acuity limit, so 8K is the right class.
  - HP Dimension is landscape 65″. A portrait full-length unit would be custom (lenticular retooling, calibration and capture-rig geometry).
  - Content must be rendered at the reflection depth 2d behind the screen. The focus–vergence conflict is then 0.33 D at 1.5 m and 0.5 D at 1 m (§6), so standing ≥1.2–1.5 m away is advisable.
- **Why Beam is the right reference design for a "3D digital mirror".** Its pipeline (multi-camera capture → real-time 3D/neural reconstruction → render from the viewer's tracked eye positions → autostereo light-field panel) is exactly what a 3D mirror needs. The only change is that the "remote participant" becomes the user, mirrored, with garments rendered on. Cost reference: ≥US$25k for 65″ hardware plus a license, before custom portrait engineering.
- **The multi-viewer limitation matters for the product.** A stylist or partner standing next to the client sees a broken or ghosted image on an eye-tracked autostereo panel. Many systems fall back to 2D for extra viewers. A 2D digital mirror shows everyone the same, correct-looking image.

### Gaps
All UNVERIFIED (search budget exhausted):
- **Sony Spatial Reality Display:** ELF-SR1 15.6″ 4K eye-tracked (launched 2020 at ~US$5k); ELF-SR2 27″ 4K (2023). 2026 status unknown.
- **Acer SpatialLabs:** eye-tracked 15.6″ and 27″ products. 2026 lineup unknown.
- **Samsung Odyssey 3D** (27″ 4K 165 Hz, lenticular + eye tracking, ~US$2k in 2025): any 2026 sizes unknown.
- **Leia Inc. / Dimenco:** merged circa 2023. Licensing relationships and 2026 status unknown.
- **HP Dimension:** native panel resolution, lenticular view count, camera count and latency not verified. Prior knowledge: six cameras and "millimetre-precise" head tracking at 60 fps.
- **Looking Glass:** prices for HLD 16″/27″/86″, and whether the legacy multiview lines (Portrait, Go, 16″/32″/65″ Spatial Displays) are discontinued, not verified.

## 6. Mirror optics and perception: accommodation and disparity mismatch, motion-parallax misregistration, vergence–accommodation conflict, and why overlaying clothes on a real reflection is physically hard

### Takeaway
In a plane mirror at distance *d*, your reflection is optically at **2d**. Anything shown by a display behind a two-way mirror is at about **d**.
- At d = 1 m the focus mismatch is **0.5 D**, borderline against the eye's ~0.3–1 D depth of focus.
- The binocular-disparity mismatch is **1.8° (108 arcmin)**, roughly 5–10× typical fusion limits. You cannot see a 2D overlay and your reflection single at the same time.
- The overlay must also move by **half** of every head movement.
- Each eye needs the overlay **31.5 mm apart** on the glass.
- The display can only **add** light, so it can never hide the clothes you are actually wearing.

Overlaying photoreal garments on a true optical reflection is therefore physically unworkable with a flat display behind glass. Half-mirror "magic mirrors" are only good for UI and text.

### Cited Findings
- Vergence–accommodation conflicts lengthen the time needed to fuse stereo stimuli, reduce stereoacuity, and cause visual fatigue and discomfort — [Hoffman, Girshick, Akeley & Banks, J. Vision 8(3):33 (2008)](https://doi.org/10.1167/8.3.33) [P].
- "Zone of comfort" for stereo displays: the discomfort produced by a given conflict depends on viewing distance and on the sign of the conflict. As recalled, content *behind* the screen is less comfortable at *near* viewing distances, which is exactly the mirror case — [Shibata, Kim, Hoffman & Banks, J. Vision 11(8):11 (2011)](https://doi.org/10.1167/11.8.11) [P; direction of effect from memory].
- The eye's depth of focus depends on pupil size, luminance and criterion. Reported values are typically a few tenths of a diopter up to about 1 D in photopic conditions — [Wang & Ciuffreda, "Depth-of-focus of the human eye: theory and clinical implications", Surv. Ophthalmol. 51, 75 (2006)](https://doi.org/10.1016/j.survophthal.2005.11.003) [P].
- Adult interpupillary distance averages ≈63 mm — [Dodgson, Proc. SPIE 5291 (2004)](https://doi.org/10.1117/12.529999) [P].

### Inferences
- **Basic plane-mirror geometry.**
  - The reflection of your body (≈ the same distance as your eyes) is a virtual image *d* behind the glass, at **2d** from your eyes.
  - On the glass, your reflection is exactly **half your height** at any distance (similar triangles, ratio d/2d). A 1.8 m person occupies 0.9 m of glass.
  - Accommodation and vergence demand for the reflection is 1/(2d) D.
  - A display behind a thin two-way mirror is at ≈d, a demand of 1/d D.
  - Useful identity: **disparity mismatch (rad) ≈ IPD (m) × focus mismatch (D)**.

| User distance *d* | Reflection at | Reflection demand | Display-plane demand | Focus mismatch | Vergence (reflection / display) | Disparity mismatch | Defocus blur, 4 mm pupil |
|---|---|---|---|---|---|---|---|
| 0.6 m | 1.2 m | 0.83 D | 1.67 D | **0.83 D** | 3.0° / 6.0° | **3.0° (180′)** | 11.5′ |
| 0.75 m | 1.5 m | 0.67 D | 1.33 D | 0.67 D | 2.4° / 4.8° | 2.4° (144′) | 9.2′ |
| **1.0 m** | 2.0 m | 0.50 D | 1.00 D | **0.50 D** | 1.8° / 3.6° | **1.8° (108′)** | 6.9′ |
| 1.25 m | 2.5 m | 0.40 D | 0.80 D | 0.40 D | 1.4° / 2.9° | 1.4° (87′) | 5.5′ |
| **1.5 m** | 3.0 m | 0.33 D | 0.67 D | **0.33 D** | 1.2° / 2.4° | **1.2° (72′)** | 4.6′ |
| 2.0 m | 4.0 m | 0.25 D | 0.50 D | 0.25 D | 0.9° / 1.8° | 0.9° (54′) | 3.4′ |

- **Interpretation.**
  - The *focus* mismatch (0.25–0.5 D at 1–2 m) is roughly at the edge of, or inside, the depth of focus. On its own it means mild blur and fatigue, not failure.
  - The *disparity* mismatch (54–180 arcmin) far exceeds the eye's central fusional range (Panum's area, a textbook figure of ~10–30 arcmin at the fovea; not verified this session). It also exceeds the ~1° budget commonly used in stereoscopic content practice.
  - So if you fixate your reflected torso, a 2D garment overlay drawn at the mirror plane appears **doubled**. If you fixate the overlay, your body appears doubled. The garment cannot look "on" you.
- **Head-motion (parallax) misregistration.**
  - To overlay body point B for an eye at E, the pixel must sit where line E→B′ (B′ = B's mirror image) crosses the glass, i.e. at the midpoint (x_E + x_B)/2.
  - If the head moves Δ while the body stays still, the correct pixel moves Δ/2.
  - Without eye tracking, the angular error is (Δ/2)/d: 2 cm → 0.57° and 10 cm → 2.9° at d = 1 m; 10 cm → 1.9° at 1.5 m.
  - With eye tracking you can be correct for **one** eye (or a cyclopean point). The two eyes need pixels separated by **IPD/2 = 31.5 mm on the glass at any distance**, which a 2D display cannot supply. A stereo (autostereo) panel behind the half-mirror could supply per-eye images, but the focus mismatch remains.
- **Additive light: no occlusion.**
  - A half-mirror passes the display's light *on top of* the real reflection. Worked example (Lambertian, typical values assumed): clothing with reflectance 0.5 under 300 lx has L = ρE/π ≈ 48 cd/m². Through a mirror with R ≈ 0.7 that becomes ≈33 cd/m².
  - A 500 cd/m² display behind glass with T ≈ 0.3 adds ≈150 cd/m².
  - Bright overlays can dominate, but a **black or dark garment cannot cover a white shirt**: the 33 cd/m² of shirt always shows through. Garments look like glowing, translucent ghosts.
  - An occlusion mask at the mirror plane fails for the same reasons: it sits at depth d, not 2d, so it is diplopic and offset 31.5 mm between the eyes.
- **The only depth-correct optical overlay ("deep-cabinet" half-mirror).** Put the display a distance g behind the glass. It is then seen at d + g, which equals the reflection's 2d when **g = d**.
  - At that standing distance, focus and disparity both match, and parallax is automatically correct.
  - Body depth of ±15 cm around a reflection at 3 m spans only 0.03 D.
  - Off-design tolerance is fair: g = 1.5 m with the user at 1.0 m gives a 0.1 D mismatch, which is 0.36° (22′) of disparity.
  - Costs: a cabinet ≈1–1.5 m deep and a ≥2 m-tall, life-size rear display (the reflection is life-size at depth d behind the glass). The overlay is **still additive (ghostly)**.
  - It is physically valid, but it does not solve photoreal try-on.
- **The baseline a digital system must match.** A real mirror is zero-latency, infinitely high-resolution, correct for every viewer at once, correct in focus, disparity and parallax, and needs no power.

### Gaps
- The exact zone-of-comfort numbers from Shibata et al. and a single agreed depth-of-focus value were not re-verified. The quoted ranges are approximate.
- Mirror R/T values (≈70/30) and the luminance example are typical assumptions, not measured product specs.

## 7. Camera-based "digital mirror": viewpoint and gaze mismatch, novel-view-synthesis fixes, mirror-flip convention, and latency thresholds

### Takeaway
A camera + display "digital mirror" avoids every optical-overlay problem: the garment can fully occlude your real clothes, lighting can be re-rendered, and every bystander sees the same image. It brings three problems that can each be solved:

1. **Viewpoint.** A physical camera is never where a mirror "looks from". The mirror's virtual camera is your reflected eye, 2d away behind the glass, while a top-mounted camera sits 11–22° above eye level. Fix: a multi-camera rig plus real-time novel-view synthesis from the tracked, mirrored eye position, as Starline/Beam do.
2. **Handedness.** Flip horizontally by default: people prefer their mirror-image face (Mita et al., 1977). Offer a "how others see you" toggle.
3. **Latency.** Keep end-to-end latency ideally **≤50 ms** and certainly **≤75 ms**. In a virtual-mirror study, motor performance and simultaneity perception degraded above 75 ms, and sense of agency and body ownership declined above 125 ms.

### Cited Findings
- **Waltemate et al. (VRST 2016)** studied full-body, motion-captured virtual mirror images in a CAVE, with feedback delays from **45 to 350 ms**. Their keywords include latency, simultaneity perception, body ownership, sense of agency and virtual mirror.
  - Motor performance and simultaneity perception were affected by latencies **above 75 ms**.
  - Sense of agency and body ownership declined only **above 125 ms**, deteriorated above ~300 ms, and did not break down completely even at the longest delay.
  - Participants inferred delay more from their own motor error than from the actual delay.
  - Sources: [PDF (TU Dortmund)](https://cg.cs.tu-dortmund.de/publications/2016-latency.pdf) [S: paper and keywords confirmed by search]; [ACM DOI](https://doi.org/10.1145/2993369.2993381) [P: numbers from the abstract, recalled; full text could not be fetched].
- **Mirror-image preference:** people preferred mirror-reversed photographs of their own faces, while their close friends preferred the true (non-reversed) photographs. This is consistent with mere exposure — [Mita, Dermer & Knight, J. Personality & Social Psychology 35(8), 597 (1977)](https://doi.org/10.1037/0022-3514.35.8.597) [P].
- **Viewpoint correction by multi-camera reconstruction:** Project Starline captures the user with multiple camera pods and re-renders from the viewer's tracked eye positions to restore eye contact and correct perspective — [Lawrence et al., ACM TOG 40(6), 2021](https://doi.org/10.1145/3478513.3480490) [P]. Beam/HP Dimension commercialise this — [9to5Google](https://9to5google.com/2025/06/11/hp-dimension-with-google-beam/) [S].
- **Gaze sensitivity:** perceived eye contact tolerates more camera offset *downward* than sideways or upward — [Chen, "Leveraging the asymmetric sensitivity of eye contact for videoconferencing", CHI 2002](https://doi.org/10.1145/503376.503386) [P; thresholds roughly 1° sideways/up vs several degrees down, recalled].
- **Benchmark for camera-to-display latency:** Apple says Vision Pro's R1 chip streams new images to the displays "within 12 milliseconds" — [Apple Newsroom, June 2023](https://www.apple.com/newsroom/2023/06/introducing-apple-vision-pro/) [P].

### Inferences
- **Where a mirror "looks from".** The correct virtual camera is the user's eye reflected through the mirror plane: 2d away, at eye height, on the normal through the eye, and it moves with the head. Field of view needed to frame a 1.8 m person (eye at 1.6 m):

| User distance d | Virtual (mirror) camera at 2d needs | A physical camera at the glass would need | Top camera (2.0 m) elevation error vs eye (1.6 m) |
|---|---|---|---|
| 1.0 m | 44° vertical | 69° vertical (wrong perspective) | 21.8° |
| 1.5 m | 32° | 54° | 14.9° |
| 2.0 m | 25° | 44° | 11.3° |

  A single camera at the glass, even at eye height, shows a wider-angle, closer perspective than a mirror: larger head, smaller feet, a "fish-bowl" look. A top camera adds a looking-down view and breaks self-eye-contact. Hence the multi-camera rig (4–6+ views, as Beam uses) plus depth or neural reconstruction, rendering from the mirrored eye.
- **Correct on-screen scale.** A 2D digital mirror that should *feel* like a mirror must draw the user at **half scale** on a screen at the mirror plane (0.9 m tall for a 1.8 m person), exactly as the reflection appears on the glass. A geometrically mirror-equivalent screen therefore needs only ~1–1.2 m of usable height, though a taller screen allows for different user heights and close-ups.
  - Resolution: a portrait 85″ 4K panel (1.88 m / 3,840 px = 0.49 mm/px) gives ~1.1 arcmin per pixel at 1.5 m, about the acuity limit.
  - Inspecting fabric at 0.5 m, 4K shows 3.4′ pixels, which are visible; 8K shows 1.7′. Choose 8K for "inspect the weave" moments.
- **Flip convention.** Mirror (flipped) view by default for self-viewing. A non-flipped "as others see you" view is valuable for asymmetric garments, prints, logos and text: text reads backwards in a mirror and in a flipped digital mirror. A stylist or remote viewer should get the true view.
- **Latency budget (engineering estimate, not measured).** Camera exposure and readout at 60 fps (~8–17 ms), ISP (~5–10 ms), segmentation, pose and garment rendering (~10–30 ms), display scan-out and pixel response (~8–20 ms) total ≈ **~40–75 ms** with careful design. That meets Waltemate's 75 ms threshold with little margin. Capturing and displaying at 120 Hz cuts ~10–15 ms. Dedicated silicon shows ~12 ms is achievable for plain passthrough (Apple R1).
  - On an eye-tracked 3D panel, head-tracking latency also causes "view lag and swimming"; use motion prediction.

### Gaps
- No peer-reviewed latency threshold specific to *fashion try-on digital mirrors* was found. Studies of delay detection for one's own hand or body (e.g., Shimada et al.) were not retrieved this session.
- The full Waltemate 2016 PDF could not be fetched, so its numbers are from the recalled abstract.

## 8. AR headsets and glasses as an alternative (Apple Vision Pro, Meta Orion / Meta Ray-Ban Display, Samsung Galaxy XR / Android XR, Snap Specs)

### Takeaway
Headsets solve per-eye depth: they can render garments at the reflection's 2d depth with correct disparity. Video-passthrough MR headsets (Vision Pro, Galaxy XR) can even occlude your real clothes in the passthrough image of a real mirror. But the reflection then shows **a headset on your face**: hair, makeup and expression are hidden. Add ~0.5–0.65 kg on the head and limited FOV and resolution, and they defeat the purpose of seeing yourself. Optical see-through glasses cannot occlude real clothing, and consumer models have too little FOV: a full-body reflection needs **~32° vertical at 1.5 m and ~44° at 1 m**. Headsets are unsuitable as the primary luxury try-on and plausible only as a secondary "virtual wardrobe" experience.

### Cited Findings
- **Apple Vision Pro** (video passthrough): R1 delivers new images within **12 ms**; dual micro-OLED displays with 23 million pixels in total — [Apple Newsroom, June 2023](https://www.apple.com/newsroom/2023/06/introducing-apple-vision-pro/) [P].
- **Meta Orion** (optical see-through AR prototype, Sept 2024): ~70° field of view, silicon-carbide waveguide lenses, ~98 g; a prototype not offered for sale — [Meta Newsroom, Sept 2024](https://about.fb.com/news/2024/09/introducing-orion-our-first-true-augmented-reality-glasses/) [P; URL not re-verified].

### Inferences
- **FOV needed to overlay a full-body reflection.** The reflection is at 2d. Vertical extent: 44° at d = 1 m, 32° at 1.5 m, 25° at 2 m. Horizontal for a 0.8 m-wide outfit: ~15° at 1.5 m.
  - A ~20°-class monocular display (the class of Meta Ray-Ban Display; spec UNVERIFIED) covers only part of the torso, in one eye, with no stereo.
  - A 70°-class display (Orion) could cover the body, but it is a prototype.
- **Occlusion.** Optical see-through combiners add light, like a half-mirror. They cannot darken the real shirt under a virtual jacket, so dark or opaque garments look ghostly. Occlusion-capable see-through optics exist only as research prototypes.
- **Video passthrough** (Vision Pro, Galaxy XR) *can* fully replace your clothes in the passthrough view and render at correct stereo depth. But:
  - the user wears a ~0.5–0.65 kg headset (weights UNVERIFIED for current models);
  - their face and hair are covered in the reflection;
  - passthrough cameras sit centimetres away from the eyes, causing slight perspective warp;
  - full-body pose tracking of oneself in a mirror is not a native feature.
  
  A fully virtual alternative inside the headset is also possible: your scanned avatar in a virtual mirror, as in Waltemate's setup. But that shows *an avatar*, not you.
- **Product fit.** For wealthy clients, the friction (putting on a headset, hair and makeup disruption, hygiene, isolation from the stylist or partner) is a strong negative. A glasses-free mirror is the right primary interface.

### Gaps
All UNVERIFIED (search budget exhausted); prior knowledge to mid-2026:
- **Meta Ray-Ban Display:** launched Sept 2025 at ~US$799 with the Neural Band; monocular ~600×600 px, ~20° FOV.
- **Samsung Galaxy XR:** Android XR video-passthrough headset, launched Oct 2025 at ~US$1,799.
- **Apple Vision Pro (M5):** refreshed Oct 2025 at ~US$3,499.
- **Snap Specs:** consumer launch announced for 2026; whether it actually shipped in 2026, and its FOV and price, are unknown.
- **Android XR smart-glasses partners** (e.g., Warby Parker / Gentle Monster; Xreal "Project Aura"): 2026 launch status unknown.
- **Microsoft HoloLens 2:** production reportedly ended in 2024. The product is effectively discontinued; confirm before citing.

## 9. Comparison table and physics-grounded recommendation

### Takeaway
Only two approaches can show a client photoreally "wearing" a scanned garment in 2026:
1. **Primary (today): a camera-based 2D digital mirror** on a large portrait display, with multi-camera novel-view rendering.
2. **Premium upgrade: an eye-tracked autostereoscopic light-field version** of the same idea (the Google Beam / HP Dimension class).

True holography is physically allowed but ~10^5–10^6× beyond hardware at life size. Volumetric displays cannot scale. Pepper's-ghost boxes and LED fans are 2D. Overlaying garments on a real reflection through a two-way mirror fails on disparity, parallax and occlusion. Any "hologram" branding should be understood internally as marketing language.

### Cited Findings
- HP Dimension with Google Beam: 65″, US$24,999 plus a separate Beam license, late-2025 shipping, 1:1 use — [9to5Google](https://9to5google.com/2025/06/11/hp-dimension-with-google-beam/); [Futurum](https://futurumgroup.com/insights/can-hp-dimension-with-google-beam-justify-a-25k-price-tag-for-3d-collaboration/) [S].
- Looking Glass is active in 2026 (SID 2026 award; musubi; 86″ HLD pre-orders) — [Looking Glass blog](https://blog.lookingglassfactory.com/looking-glass-receives-sid-2026-display-of-the-year-award-for-hololuminescenttm-display-technology/); [86″ HLD](https://lookingglassfactory.com/86-hld) [S].
- Light Field Lab: no confirmed deliveries found as of 2026 — [CB Insights](https://www.cbinsights.com/company/light-field-lab) [S].
- Swave's HXR SLM (CES 2026 honoree) targets AR glasses and HUDs, not large displays — [CES 2026](https://www.ces.tech/ces-innovation-awards/2026/holographic-extended-reality-onyx-spatial-light-modulator/) [S].
- Latency target from the virtual-mirror study (>75 ms degrades performance; >125 ms degrades agency and ownership) — [Waltemate et al. 2016](https://cg.cs.tu-dortmund.de/publications/2016-latency.pdf) [S/P].

### Inferences
**Comparison table** (costs are approximate. Only the HP Dimension price is verified; others are marked U = unverified prior-knowledge estimate).

| Approach | Physically feasible at life size? | Image quality for garments | Life-size | Glasses-free | Multi-viewer | Approx. 2026 cost | Commercially available? | Fit as "try-on mirror" |
|---|---|---|---|---|---|---|---|---|
| True CGH, static ±30° view | Physics yes. Hardware no: needs ~10^13 px, ~14 Pb/s | Ideal in principle | No (lab displays are cm-scale) | Yes | Yes (within aperture) | Not purchasable | No | No (decades away, if ever) |
| Eye-tracked "viewing-window" holography | Plausible (~4.4×10^8 px), unbuilt at this scale | Potentially excellent, with focus cues | Not demonstrated | Yes | 1 viewer | R&D only | No | No (research) |
| Volumetric (optical / acoustic trap, plasma) | No: needs ~20–60 km/s scan speed vs ≤8.75 m/s | Translucent points, no occlusion | No (mm–cm) | Yes | Yes (360°) | Lab rigs | No (research / novelty) | No |
| Swept-volume (Voxon-type) | Small volumes only | Low-resolution, translucent | No | Yes | Yes | ~US$10k class (U) | Niche | No |
| Fog screen | 2D only | Low contrast, wavering | Size yes, 3D no | Yes | Yes | U | Niche | No |
| Pepper's ghost / hologram box (Proto, Holobox, ARHT, Looking Glass 86″ HLD) | Yes (2D video with depth illusion) | Good 2D video; flat figure | Yes | Yes | Yes | Tens of k US$ (U); HLD 86″ price not found | Yes (ARHT status U) | Only as a "presence" display for a pre-rendered avatar, not a mirror |
| LED fan (HYPERVSN) | Yes (2D) | Low; radial artifacts | Tiled, partly | Yes | Yes | ~US$1–5k per unit (U) | Yes | No |
| Aerial imaging plate / AIRR | Yes, but bulky at life size | Floating, but flat; limited cone | Hard (≥1×2 m plate + equal depth) | Yes | Limited cone | U | Small sizes | No |
| Multiview light field (Looking Glass legacy, Light Field Lab) | Yes, but pixel-starved (~25× 8K for 100 views at 4K) | 3D but low per-view resolution at large size | LFL claims modular walls; unproven delivery | Yes | Yes | Not public (U) | LFL: no confirmed 2026 deliveries | Not yet |
| **Eye-tracked autostereo light field (Beam / HP Dimension class; 15–27″ Sony/Acer/Samsung monitors)** | **Yes (65″ exists; portrait full-length = engineering)** | **High: stereo + motion parallax; VAC 0.33 D at 1.5 m** | **Near life-size (65″); custom portrait** | **Yes** | **1 viewer (others see degraded image)** | **US$24,999 + license for 65″ (verified); monitors ~US$2–5k (U)** | **Yes (1:1 telepresence product)** | **Best "true 3D" option; custom integration** |
| **2D camera-based digital mirror (portrait 75–98″ 4K/8K + multi-camera NVS)** | **Yes** | **Highest photorealism; full occlusion; relightable** | **Yes** | **Yes** | **Yes (same image for all)** | **~US$5–30k hardware (U estimate: panel + cameras + GPU)** | **Components yes; integration custom** | **Best overall today** |
| Half-silvered "magic mirror" + display behind | Yes, but overlay depth wrong (1.2–1.8° disparity at 1–1.5 m), additive only | Ghostly, translucent garments | Yes | Yes | Overlay correct for 1 eye of 1 viewer | ~US$1–10k (U) | Yes | UI and text only, not garments |
| AR/MR headset or glasses | Per-eye depth yes; FOV, occlusion, headset-in-reflection no | Passthrough MR good; optical see-through ghostly | Passthrough yes; most glasses no FOV | No | Each person needs a device | ~US$0.8–3.5k (U) | Yes | Secondary "virtual wardrobe" only |

**Recommendation (physics-grounded).**
1. **Do not promise a free-floating hologram.** Light cannot form an all-angle image in empty air (§1). Life-size holographic video is short of 2026 hardware by ~10^5–10^6× in pixels and ~10^5× in bandwidth (§2). Volumetric displays fall 3–4 orders of magnitude short on scan speed (§3).
2. **Do not overlay garments on a real reflection with a display behind a two-way mirror.** At 1–1.5 m the overlay sits 0.33–0.5 D and 1.2–1.8° of disparity away from the reflection. It must shift by half of every head movement, needs 31.5 mm of different placement per eye, and cannot hide real clothes (§6).
3. **Build a camera-based digital mirror.**
   - Display: a portrait large-format panel (≥75–85″, 8K preferred for fabric close-ups; ~1 arcmin per pixel at 1.5 m).
   - Capture: a ring of 4–6+ synchronised cameras. Render from the user's tracked, *mirrored* eye position (Starline/Beam-style novel-view synthesis) at mirror-correct half scale.
   - Flip horizontally by default (Mita et al.), with an "as others see you" toggle.
   - Target ≤50 ms end-to-end latency, with a hard limit of 75 ms (Waltemate et al.).
   - Advantages: fully occluding, photoreal garments; correct for everyone in the room; buildable from commercial parts in 2026.
4. **Premium tier:** an eye-tracked autostereoscopic light-field panel (the Beam / HP Dimension class; verified reference price US$24,999 plus license for 65″ landscape) gives the primary viewer real stereo depth and motion parallax. Render the reflection at 2d behind the screen and ask the user to stand ≥1.2–1.5 m away to keep VAC ≤0.33–0.4 D. Expect custom portrait engineering, and a degraded image for second viewers.
5. **Optional "hologram" showpiece:** a life-size hologram-box or thin HLD-style display (e.g., Looking Glass 86″) to present the client's avatar in outfits to a group. Internally, describe it accurately as 2D video with a depth illusion.
6. **Watch list:** near-eye holography (Swave HXR, VividQ, Stanford/Meta/NVIDIA research) for future AR glasses; Light Field Lab (if it ships at scale); successors to Looking Glass's HLD.

### Gaps
- The web-search budget was exhausted, so the following could not be verified: current prices and statuses of Proto, Holoconnects, ARHT, HYPERVSN, Voxon, ASKA3D, Sony, Acer, Samsung, Leia, Meta Ray-Ban Display, Galaxy XR, Snap Specs and Vision Pro; and HP Dimension's 2026 delivery status.
- The digital-mirror hardware cost range is the researcher's estimate, not a sourced figure.
- Whether any company already sells a portrait eye-tracked light-field "3D mirror" was not checked. The competitor landscape is out of scope and covered by other researchers.
