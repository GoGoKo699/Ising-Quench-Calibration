import numpy as np

# Compare a finite split pulse's averaged log survival with its constant term.
s, h = .37, .09
pulse = np.array([2., .8, 1.7, -.1, .6, .3, 0.])
phase = (np.arange(4096) + .5) * (2*np.pi/4096)
lo = np.ones_like(phase, dtype=complex)
hi = np.zeros_like(lo)
c, t = np.cos(2*h*s), -1j*np.sin(2*h*s)
for b in pulse:
    d = h*b + phase/4
    lo, hi = (c*lo+t*hi)*np.exp(2j*d), (t*lo+c*hi)*np.exp(-2j*d)
assert np.max(abs(abs(lo)**2+abs(hi)**2-1)) < 1.e-11
loss = np.mean(-np.log(abs(lo)**2))*np.pi/(2*h)
ceiling = -np.pi*len(pulse)/h*np.log(c)
assert 0 < loss <= ceiling + 1.e-10
print('finite pulse integral and ceiling', loss, ceiling)

# Quadrature over the outer pieces, using the exact primitive for normalization.
z, weights = np.polynomial.legendre.leggauss(160)
for T, w in [(60., 0.), (200., .005), (600., .2), (5000., .5)]:
    a = max(1/T, np.sqrt(w/T))
    J = w+2*a*max(1., (w*T)**.25)
    tail = 1-J/2
    C = (J+8*a*(1-(1+tail/a)**(-.25)))/(T*a*a)
    half = np.dot(weights, (1+.5*tail*(z+1)/a)**(-1.25))*.5*tail
    assert abs((J+2*half)/(C*a*a)-T) < 1.e-7*T
    print('T, width, speed factor', T, w, C)

# Evolve the limiting crossing on a finite interval, using exact midpoint gates.
def eigenbasis(u,x):
    return np.linalg.eigh(np.array([[-u,x],[x,u]]))[1]
L, steps = 14., 14000
du = 2*L/steps
for x in (.2, .4, .65):
    v = eigenbasis(-L,x)[:,0].astype(complex)
    for u in np.linspace(-L+du/2,L-du/2,steps):
        r = np.hypot(x,u)
        a,b = v
        v = np.cos(2*r*du)*v-1j*np.sin(2*r*du)/r*np.array([-u*a+x*b,x*a+u*b])
    prob = abs(eigenbasis(L,x)[:,1] @ v)**2
    assert abs(prob-np.exp(-2*np.pi*x*x)) < 1.e-3
    print('scaled momentum and excitation', x, prob)
print('OK')
