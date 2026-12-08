"""
ran_exp.py alk
12/8/2026
experiment with random number generators, class notes
"""

from numpy import exp
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng()

# Probability of getting a 1 from a die

p1 = 0.16667
rolls = 6000
n1 = 0 # number of rolls w/ 1

for r in range(rolls):
    if rng.random() <= p1:
        n1 += 1

print(f'# of rolls of 1 in 6000 throws: n1 = {n1:,}')

# random walks
def step4(rng, steps):
    direcs = rng.integers(4, size = steps)
    # print(direcs[:20])
    # rather than using a for loop, let direcs index code
    code = np.array(((1., 0.),
                    (0., 1.),
                    (-1., 0.),
                    (0., -1.)))

    return code[direcs]

# print(step4(rng, 10))

def stepg(rng, steps):
    '''Uses the Gaussian function to calculate random steps'''
    steps = rng.normal(size = (steps, 2))
    return steps

def stepc(rng, steps):
    '''Uses the Cauchy function to calculate random steps'''
    steps = rng.standard_cauchy(size = (steps, 2))
    return steps

def makewalk(rng, stepfunc, steps):
    '''returns (steps + 1 by 2) array'''

    walk = np.zeros((steps + 1, 2))
    wsteps = stepfunc(rng, steps)
    for s in range(steps):
        walk[s + 1] = walk[s] + wsteps[s]
    return walk

# print(makewalk(rng, step4, 10))

WALKS = 10
STEPS = 30_000
for w in range(WALKS):
    walk = makewalk(rng, stepc, STEPS)
    plt.plot(walk[:, 0], walk[:, -1])

plt.show()