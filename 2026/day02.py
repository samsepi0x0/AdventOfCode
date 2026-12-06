
def part01(colors):
    index = 0
    seq = "roygbv"
    steps = 0
    N = len(seq)

    for color in colors:
        nextIndex = seq.index(color)
        if (index < nextIndex):
            steps += nextIndex - index
        else:
            steps += (N - index) + nextIndex
        index = nextIndex

    return steps

def part02(colors):
    index = 0
    seq = "roygbv"
    maxSteps = 0
    N = len(seq)

    freq = {'r' : 0, 'o' : 0, 'y' : 0, 'g' : 0, 'b' : 0, 'v' : 0}
    for color in colors:
        freq[color] += 1

    newSeq = ""
    newSeq = newSeq + ("r" * freq['r'])
    newSeq = newSeq + ("v" * freq['v'])
    newSeq = newSeq + ("b" * freq['b'])
    newSeq = newSeq + ("g" * freq['g'])
    newSeq = newSeq + ("y" * freq['y'])
    newSeq = newSeq + ("o" * freq['o'])
    
    maxSteps = part01(newSeq)
    return maxSteps


def main():
    lines = open("day2.txt").readlines()[0]
    colors = [i for i in lines.strip()]

    part_01 = part01(colors)
    part_02 = part02(colors)

    print(f"Part 01 : {part_01}")
    print(f"Part 02 : {part_02}")

main()
