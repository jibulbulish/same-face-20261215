# SPDX-License-Identifier: MIT
import os
TEXT = """SAME-FACE:Nara(swap FACE=reuse)
FACE LOCK verbatim:Nara,28,oval face,narrow chin,tan #C68863 skin,pores visible,almond brown eyes 1 eye-width apart,straight thick brows,left brow 2mm higher,narrow straight nose,full #A85D4F lips,closed smile,2mm mole left cheek under eye,black centre-part hair,collarbone,no fringe.
STYLE+LIGHT LOCK verbatim:35mm film photo,#1F4A4D/#D9A441/#E8DCC8,fine grain,soft window key left 45deg 5500K,amber rim right,low contrast,f/2.8.
TEMPLATE:[FACE]+[STYLE+LIGHT],{scene=rainy cafe},{pose=seated 3/4,gaze lens},{wardrobe=cream knit},{camera=85mm eye-level waist-up 4:5};neg:new face,beauty filter,plastic skin,neon,flash
3 SCENES(same locks,slots only):1 cafe/cream knit/seated 2 night-market/teal jacket/walking 3 studio/rust shirt/arms crossed.Seed4217,same ref,face-weight.85.
CHECKLIST:PASS iff mole,brow-lift,eye-gap,hairline=ref;pores visible;key left 5500K,only 3 hexes;5 fingers/hand;no extra mole/fringe.FAIL:reroll same seed,1 slot only;drift->weight.9."""
assert 1 <= len(TEXT) <= 1000
out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
with open(out, "w", encoding="utf-8") as f:
    f.write(TEXT)
