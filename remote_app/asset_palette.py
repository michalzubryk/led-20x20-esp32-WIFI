"""Selective LED palettes for bundled motifs, not a global RGB calibration."""
def correct_frame(frame, profile):
    if len(frame)!=1200:raise ValueError('Expected 20x20 RGB')
    result=list(frame)
    for i in range(0,1200,3):
        x,y=(i//3)%20,(i//3)//20
        r,g,b=frame[i:i+3]
        if not max(r,g,b):continue
        # Preserve skin/beard; only recolor the hat, cap tail and coat.
        red_area=profile=='santa' and (y<=5 or y>=13 or (x>=14 and y<10))
        if red_area and r>1.55*g and r>1.3*b:
            result[i:i+3]=[r,0,0]
            continue
        # Pure green branches avoid a cyan cast on the physical curtain.
        # Applied before animation lamps, so ornaments keep their own colors.
        if profile=='tree' and y>=5 and g>r and g>1.5*b:
            result[i:i+3]=[0,g,0]
            continue
        # Warm only the tree's top decoration.
        warm=profile in ('gold','flame','pumpkin') or (profile=='tree' and y<=4)
        if profile=='flame' and y>=9:warm=False
        # Avoid neutral whites, blue/purple, brown/orange and genuine greens.
        if warm and r>=.9*g and g>=.8*r and b<=.55*r:
            result[i:i+3]=[max(r,g),round(max(r,g)*.65),0]
    return result
