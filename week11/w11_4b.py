import time
import numpy as np
import matplotlib.pyplot as plt
from scipy.sparse import lil_array
from scipy.sparse.linalg import cg

start = time.perf_counter()

# IVP
l = 1.0 # square edge length [m]
vvtop = 100.
vvbot = -100.
vvleft = 0.
vvright = 0. # voltages on edges [V]
nn = 800 # points on each edge
nnsq = nn*nn

# make grid, set boundaries
vv = np.zeros((nn, nn))
vv[-1, :] = vvtop
vv[0, :] = vvbot
vv[:, 0] = vvleft
vv[:, -1] = vvright
# print(vv)

def k(row, col):
    '''Returns index 0...nnsq - 1 into a sparse array'''
    return row * nn + col

ll = lil_array((nnsq, nnsq))
b = np.zeros(nnsq)

for row in range(nn):
    for col in range(nn):
        k0 = k(row, col)
        ll[k0, k0] = -4
        if col < nn - 1:
            ll[k0, k(row, col + 1)] = 1
        else:
            b[k0] -= vvright
        if col > 0:
            ll[k0, k(row, col - 1)] = 1
        else:
            b[k0] -= vvleft
        if row < nn - 1:
            ll[k0, k(row + 1, col)] = 1
        else:
            b[k0] -= vvtop
        if row > 0:
            ll[k0, k(row - 1, col)] = 1
        else:
            b[k0] -= vvbot

ll = ll.tocsr()

rtol = 1e-6
v, info = cg(ll, b, rtol = rtol)

vv = v.reshape((nn, nn))
print(f'V_center = {vv[nn // 2, nn // 2]:.3f} V')
plt.imshow(vv, extent = (0, l, 0, l), origin = 'lower')
plt.xlabel(r'$x$ (m)')
plt.ylabel(r'$y$ (m)')
plt.title(r'$V(x, y)$ (V)')
plt.colorbar()

end = time.perf_counter()

print(f'Time taken: {end - start:.3f}s')
plt.show()
