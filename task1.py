import math

#xi = [15, 20, 25, 30, 35, 40, 45, 50, 55]
#mi = [6, 13, 38, 74, 106, 85, 30, 10, 4]
xi = [0.3, 0.5, 0.7, 0.9, 1.1, 1.3, 1.5, 1.7, 1.9, 2.1, 2.3]
mi = [7, 9, 28, 27, 30, 26, 21, 25, 22, 9, 5]

step = xi[1] - xi[0]
N = sum(mi)
print(f"N: {N}")

avg = 0
for x, m in zip(xi, mi):
    avg += x * m
avg /= N

print(f"Average: {avg:.3f}")

Ssq = 0
for x, m in zip(xi, mi):
    Ssq += m * ((x - avg) ** 2)
Ssq /= N
S = Ssq ** 0.5

print(f"Ssq: {Ssq:.3f}")
print(f"S: {S:.3f}")


def whatever_the_fuck_this_is(u: float) -> float:
    return (math.e ** (-(u ** 2) / 2)) / math.sqrt(math.pi * 2)


Xsqobs = 0

for x, m in zip(xi, mi):
    ui = (x - avg) / S
    wtfts = whatever_the_fuck_this_is(ui)
    ni0 = N * step * wtfts / S
    this_shit = (m - ni0) ** 2 / ni0
    Xsqobs += this_shit

    print(f"{x}\t{ui:.3f}\t{wtfts:.3f}\t{ni0:.3f}\t{m}\t{this_shit:.3f}")


print(Xsqobs)

