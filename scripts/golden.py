def one_output(h, x, n):
    l = 0
    for i in range(len(h)):
        if n - i >= 0:
            l = l + h[i] * x[n - i]
    return l

def fir(h, x):
    m = []
    for i in range(len(x)):
        l = one_output(h, x, i)
        l = l + 0x4000
        l = l>>15
        if l > 32767:
            l = 32767
        elif l < -32768:
            l = -32768
        m.append(l)
    return m

h = [16384, 8192, 8192] + [0] * 13
print(fir(h, [8, 4, 0]))

ramp = [100 * (k + 1) for k in range(16)]
print(fir(ramp, [32767] + [0] * 19))
print(fir(ramp, [16384] * 20))
print(fir([32767] * 16, [32767] * 20))
print(fir([1] + [0] * 15, [16383, 16384, -16384, -16385, 0]))