import numpy as np

class Neuron:
    #Use CubicSpline a priori
    #Elementary class
    def __init__(self):
        self.weight = 0
        self.bias = 0
        self.f = None
        self.g = None
        self.rho = None
        self.sigma = None

class Entity:
    def __init__(self):
        pass

    def align_input(self):
        pass

    def forward(self):
        pass

    def backward(self):
        pass

    def run(self, inp):
        self.align_input()
        self.forward()
        self.backward()
        return self.output()
