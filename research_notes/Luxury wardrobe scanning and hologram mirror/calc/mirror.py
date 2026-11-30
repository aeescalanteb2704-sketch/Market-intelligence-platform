import math
IPD=0.063
print("d(m) | refl dist | D_refl | D_display | mismatch D | vergence refl(deg) | vergence disp(deg) | disparity diff (deg / arcmin) | blur@4mm pupil (arcmin)")
for d in [0.6,0.75,1.0,1.25,1.5,2.0]:
    Dr=1/(2*d); Dd=1/d; mm=Dd-Dr
    vr=math.degrees(2*math.atan(IPD/2/(2*d))); vd=math.degrees(2*math.atan(IPD/2/d))
    blur=0.004*mm  # rad
    print(f"{d:4} | {2*d:4} m | {Dr:.3f} | {Dd:.3f} | {mm:.3f} | {vr:.2f} | {vd:.2f} | {vd-vr:.2f} / {(vd-vr)*60:.0f}' | {math.degrees(blur)*60:.1f}'")
print("\nHead lateral motion: required overlay shift at mirror plane = delta/2 ; untracked angular error = (delta/2)/d")
for d in [1.0,1.5]:
    for delta in [0.02,0.05,0.10]:
        e=delta/2; print(f"d={d} delta={delta*100:.0f}cm -> shift {e*100:.1f} cm, angular error {math.degrees(math.atan(e/d)):.2f} deg")
print("Per-eye overlay offset at mirror plane = IPD/2 =", IPD/2*1000, "mm (independent of d)")
print("\nVertical FOV needed to see full reflection (eye 1.6 m, head top 1.8 m, feet 0): ")
for d in [0.75,1.0,1.5,2.0]:
    L=2*d
    v=math.degrees(math.atan(1.6/L)+math.atan(0.2/L))
    vcam=math.degrees(math.atan(1.6/d)+math.atan(0.2/d))
    print(f"d={d}: from reflected eye (virtual cam at {L} m) = {v:.1f} deg ; physical camera at mirror plane would need {vcam:.1f} deg")
print("\nTop-mounted camera elevation error (camera 2.0 m, eye 1.6 m):")
for d in [1.0,1.5,2.0]:
    print(f"d={d}: {math.degrees(math.atan(0.4/d)):.1f} deg")
print("\nMirror image of 1.8 m person on glass =", 1.8/2, "m tall (any distance)")
print("\nDeep-cabinet half-mirror: display at depth g behind glass is seen at d+g; equals reflection (2d) when g=d. For d=1.5 m, mismatch if g=0.3 m:")
for d,g in [(1.5,0.3),(1.5,1.5),(1.0,1.0),(1.5,1.0)]:
    print(f"d={d}, g={g}: display at {d+g} m ({1/(d+g):.3f} D) vs reflection {2*d} m ({1/(2*d):.3f} D): mismatch {abs(1/(d+g)-1/(2*d)):.3f} D")
print("\nBody depth +/-0.15 m around reflection at 3 m: D range", 1/2.85-1/3.15)
