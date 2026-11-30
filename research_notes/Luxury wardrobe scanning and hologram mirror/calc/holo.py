import math
lams = {'blue':450e-9,'green':532e-9,'red':633e-9}
print("== Max diffraction half-angle theta = asin(lambda/2p) ==")
for p in [12.5e-6, 8e-6, 3.74e-6, 1e-6, 0.5e-6, 0.45e-6]:
    row=[]
    for k,l in lams.items():
        s=l/(2*p)
        row.append(f"{k}:{math.degrees(math.asin(s)) if s<=1 else float('nan'):.2f}deg")
    print(f"p={p*1e6:.2f}um ->", ", ".join(row))
print("\n== Pitch needed p = lambda/(2 sin theta) ==")
for th in [5,10,15,20,30,45,60,90]:
    print(f"theta=+/-{th}deg ->", ", ".join(f"{k}:{l/(2*math.sin(math.radians(th)))*1e9:.0f}nm" for k,l in lams.items()))
W,H=1.0,2.0
K8=7680*4320; K4=3840*2160; GAEA=4160*2464
print(f"\n8K={K8:,} 4K={K4:,} GAEA-2={GAEA:,}")
print("\n== Pixel count 1m x 2m full parallax ==")
for p in [0.45e-6,0.5e-6,0.532e-6,0.633e-6,1.0e-6,3.74e-6]:
    N=(W/p)*(H/p)
    print(f"p={p*1e9:.0f}nm: Nx={W/p:.3e} Ny={H/p:.3e} N={N:.3e}  x8K={N/K8:.2e}  xGAEA={N/GAEA:.2e}")
# mirror-equivalent half size 0.6 x 1.0
p=0.45e-6
N=(0.6/p)*(1.0/p); print(f"half-size 0.6x1.0 m @450nm: N={N:.3e} x8K={N/K8:.2e}")
print("\n== Data rate (3 colors, 8 bit, 60 Hz) ==")
for p in [0.45e-6,0.5e-6]:
    N=(W/p)*(H/p)
    bps=N*3*8*60
    frameTB=N*3/1e12
    print(f"p={p*1e9:.0f}nm N={N:.3e}: {bps:.3e} b/s = {bps/1e15:.1f} Pb/s; frame={frameTB:.1f} TB; HDMI2.1(48G) links={bps/48e9:,.0f}; DP2.1 UHBR20(80G)={bps/80e9:,.0f}")
r8k=K8*30*60
print(f"8K60 10-bit RGB uncompressed = {r8k/1e9:.1f} Gb/s; ratio to holo(450nm)={(W/0.45e-6)*(H/0.45e-6)*3*8*60/r8k:.2e}")
print("\n== HPO hologram: horizontal at 450nm, vertical at 1 arcmin from 1.5 m ==")
dv=1.5*math.radians(1/60); rows=H/dv; Nx=W/0.45e-6
N=Nx*rows; print(f"vertical pitch={dv*1e3:.3f}mm rows={rows:,.0f} N={N:.3e} x8K={N/K8:.1f} rate={N*3*8*60/1e12:.2f} Tb/s")
print("\n== Etendue / SBP ==")
th=math.radians(30); A=W*H
G=math.pi*A*math.sin(th)**2
print(f"G = pi*A*sin^2(30) = {G:.3f} m^2 sr")
for k,l in lams.items():
    sbp=(2*W*math.sin(th)/l)*(2*H*math.sin(th)/l)
    print(f"SBP({k}) = {sbp:.3e}")
print("\n== Scale a GAEA-2 (4160 px x 3.74um) to 1 m wide ==")
w=4160*3.74e-6; s=532e-9/(2*3.74e-6)
M=1.0/w; s2=s/M
for L in [1.5,2.0]:
    print(f"SLM width={w*1e3:.2f}mm theta={math.degrees(math.asin(s)):.2f}deg  M={M:.1f}  theta'={math.degrees(math.asin(s2)):.4f}deg  window@{L}m={2*L*math.tan(math.asin(s2))*1e3:.2f}mm")
print(f"Number of GAEA-2 needed for 1e13 px: {(W/0.45e-6)*(H/0.45e-6)/GAEA:,.0f}")
print("\n== Swave 64 GP spread over 2 m^2 ==")
peq=math.sqrt(A/64e9); print(f"equiv pitch={peq*1e6:.2f}um theta(green)={math.degrees(math.asin(532e-9/(2*peq))):.2f}deg ; shortfall vs 1e13 = {(W/0.45e-6)*(H/0.45e-6)/64e9:.0f}x")
# near-eye SBP
eb=10e-3; fov=math.radians(50)
n1=2*eb*math.sin(fov)/0.5e-6
print(f"near-eye 10mm eyebox x +/-50deg: SBP={n1**2:.2e}")
print("\n== Viewing-window strategies (blue 450nm), 1m x 2m ==")
for name,half in [("static +/-30deg",math.radians(30)),("field-lens 0.5m zone @1.5m",math.atan(0.25/1.5)),("eye-tracked 10mm window @1.5m",math.atan(0.005/1.5))]:
    p=450e-9/(2*math.sin(half)); N=(W/p)*(H/p)
    print(f"{name}: half-angle={math.degrees(half):.3f}deg p={p*1e6:.2f}um N={N:.3e} x8K={N/K8:.1f}")
p=450e-9/(2*math.sin(math.atan(0.005/1.5))); N=(W/p)*(H/p)
print(f"eye-tracked rate (2 eyes, 3 col, 8b, 60Hz) = {N*2*3*8*60/1e12:.2f} Tb/s")
print("\n== Light field panel requirements ==")
for views,perview,label in [(2,3840*2160,"eye-tracked stereo, 4K/eye"),(100,1920*1080,"100 views HD"),(100,3840*2160,"100 views 4K"),(785,3840*2160,"super-multiview 785 views 4K")]:
    N=views*perview; print(f"{label}: {N:.3e} px = {N/K8:.1f}x 8K")
ang=math.degrees(math.atan(0.002/1.5)); print(f"2mm view spacing at 1.5 m = {ang:.3f} deg -> views over 60deg = {60/ang:.0f}")
ang=math.degrees(math.atan(0.016/1.5)); print(f"16mm view spacing at 1.5 m = {ang:.3f} deg -> views over 60deg = {60/ang:.0f}")
print("\n== Volumetric single-scanner speed for life-size person ==")
area=2.0; vox=1e-3; Nv=area/vox**2
for f in [10,30]:
    path=Nv*vox; print(f"{Nv:.1e} surface voxels @1mm, {f} Hz: path/frame={path/1e3:.1f} km, speed={path*f/1e3:.0f} km/s")
print("vs acoustic trap ~8.75 m/s")
