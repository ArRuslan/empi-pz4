#experimental = [5, 6, 7, 6, 7]
#control = [1, 2, 2, 2, 1]
experimental = [12, 14, 13, 16, 11, 9, 13, 15, 15, 18, 14]
control = [13, 9, 11, 10, 7, 6, 8, 10, 11]

n1 = len(experimental)
n2 = len(control)

de = sum(experimental) / n1
dc = sum(control) / n2

print(f"de = {de:.3f}")
print(f"dc = {dc:.3f}")

devei = sum((ex - de) ** 2 for ex in experimental)
devci = sum((co - dc) ** 2 for co in control)

print(f"devei = {devei:.3f}")
print(f"devci = {devci:.3f}")

deve = devei / n1
devc = devci / n2
deve **= 0.5
devc **= 0.5

print(f"deve = {deve:.3f}")
print(f"devc = {devc:.3f}")

this_fuckery = (devei + devci) / (n1 + n2 - 2) * (1 / n1 + 1 / n2)
print(f"this fuckery = {this_fuckery:.3f}")

t = (de - dc) / this_fuckery
print(f"t = {t:.3f}")

k = n1 + n2 - 2
print(k)


