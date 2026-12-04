import matplotlib.pyplot as plt
import math
 
class Oscillator:
    def __init__(self, m, k, x0, v0):
        self.m = m
        self.k = k
        self.x = x0
        self.v = v0
        self.t = 0
 
    def acceleration(self):
        return -self.k * self.x / self.m
 
    def step(self, dt):
        a = self.acceleration()
        self.v = self.v + a * dt
        self.x = self.x + self.v * dt
        self.t = self.t + dt
 
    def energy(self):
        return 0.5 * self.m * self.v ** 2 + 0.5 * self.k * self.x ** 2
 
 
class Simulator:
    def __init__(self, fname):
        f = open("oscillator.txt")
        lines = f.readlines()
        f.close()
 
        m = float(lines[0])
        k = float(lines[1])
        x0 = float(lines[2])
        v0 = float(lines[3])
 
        self.osc = Oscillator(m, k, x0, v0)
 
    def run(self, t_max, dt):
        self.ts = [self.osc.t]
        self.xs = [self.osc.x]
        self.vs = [self.osc.v]
        self.es = [self.osc.energy()]
 
        n = int(t_max // dt)
        for i in range(n):
            self.osc.step(dt)
            self.ts.append(self.osc.t)
            self.xs.append(self.osc.x)
            self.vs.append(self.osc.v)
            self.es.append(self.osc.energy())
 
    def plot(self):
        plt.subplot(2,2,1)
        plt.plot(self.ts, self.xs)
        plt.xlabel("t")
        plt.ylabel("x")
        plt.grid()
 
        plt.subplot(2,2,2)
        plt.plot(self.ts, self.vs)
        plt.xlabel("t")
        plt.ylabel("v")
        plt.grid()
 
        plt.subplot(2,2,3)
        plt.plot(self.ts, self.es)
        plt.xlabel("t")
        plt.ylabel("E")
        plt.ylim(0, max(self.es) * 1.2)
        plt.grid()
 
        plt.subplot(2,2,4)
        plt.plot(self.vs, self.xs)
        plt.xlabel("v")
        plt.ylabel("x")
        plt.grid()

        plt.tight_layout()
        plt.show()
 
 
sim = Simulator("params.txt")
sim.run(15, 0.01)
sim.plot()