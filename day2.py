def main(inp, is_real):
    inp = inp.strip()
    res = 0
    # has to find next waypoint
    # rvobyg
    freq = dict()
    for c in inp:
        freq[c] = freq.get(c, 0) + 1

    inp = ""
    for k in "rvbgyo":
        for i in range(freq.get(k, 0)):
            inp += k
    print(inp)
    idx = 0
    PATTERN = "roygbv"
    for i, v in enumerate(inp):
        if v == PATTERN[idx]:
            res += 1
            idx += 1
            idx %= len(PATTERN)

        while v != PATTERN[idx]:
            res += 1
            idx += 1
            idx %= len(PATTERN)
        
    print(res)

samp_inp = r"""
roygbvroygbvroygbv
"""

real_inp = r"""
oroyoooyooroooryoyyrryryyoyoyovvrroooggogyygvooyyvgogoyvrogogooryvygyvoovogoygorogoggoovyyvgryryvovroooyvyoorvgyogryyyoyyvvogvgyoyyoogvgroyoyogyroogovyoogooyrvoggyrgyrgygyyrgogovggyovoooovrgvooogovoooyyvyovvyoroyygvrororrvoovovyryovoooyygoyvgggyyrvyoyvyoogovyyryrvgyyoovovoroooyovoyrovryyvoogooyggyvgryyvoyrgoyogvoovvgygryvyoyvoyoogygvryoogyoryyygoygvyvvoyyoyooryyovorvorooyoyoyooorvooogooryygygoooyvogovyovyooygrroyorvryvooyroyvgoyovyvygorrrvvgooygyyyyvvoogovyyyoyyrvvyyvyoyroorgyoyovyoovyvvogyyyyoyogvovrvgyryvooyvyyovgoroyvyooovoyvyyorvrroyryvyyoooovogyvvvoggyorovooyyovyrgyvyvyyvyyyoovoovrgooooovorvyyyooorroogggyyygoyoygyyvgyygyrovygyvorroovvooooooyyvyvoygryrogvoyvvoovgoyoyovvorooyovoyoyovyvyovrogogrooyvvgyvoyyyrgyrovrovgooyorygvoyooyoovygyroryvyovrooyvooyyrvrorvogyyoorgyvvyyyoryyrrygvrvovyvvroyoggvyrrovggggyyoogooggovyooyoroyyrvroyoovoyorogvyvyoryyroooogogyogyovogryygovroyvgoorryyvgygyoygoog
"""

print("Sample:")
main(samp_inp, False)

print("Actual:")
main(real_inp, True)
