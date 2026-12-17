from collections import defaultdict
from dataclasses import dataclass

"""
okay so theortiaclly this is just n^3 we just gotta add all this stuff to a set and then add

uhh also we should create a move dataclass that kinda encodes what a move does and then have a move method
"""

@dataclass
class Append:
    val: str

@dataclass
class Multiply:
    val: str

@dataclass
class Divide:
    val: str

@dataclass
class Replace:
    prev_val: str
    val: str

@dataclass 
class Octal:
    pass

@dataclass
class Backspace:
    pass

type Move = Append | Multiply | Divide | Replace | Octal | Backspace
     

def main(inp, is_real):
    inp = inp.strip().splitlines()[0]
    inp = inp.split(" ")
    moves: list[Move] = []
    for move in inp:
        move = move[1:-1]
        if len(move) == 1:
            # append
            moves.append(Append(move))
        elif len(move) == 2:
            # multiply/divide 
            if "*" in move:
                moves.append(Multiply(move[1])) 
            else:
                moves.append(Divide(move[1]))
        elif move == "bksp":
            # backspace 
            moves.append(Backspace())
        elif move == "oct":
            # octal 
            moves.append(Octal())
        else:
            # replace 
            a, b = move[0], move[-1]
            moves.append(Replace(a, b))

    print(moves)
    def apply(s: str, move: Move) -> str:
        match move:
            case Append(val):
                s += val
            case Multiply(val):
                s_int = int(s)
                val_int = int(val)
                s_int *= val_int
                s = str(s_int)
            case Divide(val):
                s_int = int(s)
                val_int = int(val)
                s_int //= val_int
                s = str(s_int)
            case Replace(prev_val, val):
                s = s.replace(prev_val, val)
            case Octal():
                s = format(int(s), "o")
            case Backspace():
                if len(s) == 1:
                    s = "0"
                else:
                    s = s[:-1]
        return str(int(s)) 

    res = set()
    for move1 in moves:
        for move2 in moves:
            for move3 in moves:
                s = "0"
                s = apply(s, move1)
                s = apply(s, move2)
                s = apply(s, move3)
                s = str(int(s))
                res.add(s)
    print(res)
    ret = 0
    for c in res:
        ret += int(c)

    print(ret)


samp_inp = r"""
[9] [*9] [/2] [1->9] [oct] [bksp]
"""

real_inp = r"""
[0->9] [oct] [1->9] [*6] [7] [bksp] [5] [*9] [/2]
"""

print("Sample:")
main(samp_inp, False)

print("Actual:")
main(real_inp, True)
