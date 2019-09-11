import numpy as np
import jsonreader as jr
from entity import Entity

class Type:
    partition = 0
    chain = 1
    ring = 2
    order = 3
    hierarchy = 4
    tree = 5

    def random():
        return np.random.randint(6)

class Element:
    def __init__(self, i):
        self.id = i
        #math
        self.rho = None             #retropropagation
        self.g = None               #external error (sum error of children)
        self.f = None               #internal error (from its own activation)
        self.sigma = None           #activation
        self.d_weight = None        #(m, s) of normal
        self.d_bias = None          #(m, s) of normal
        self.as_parent = None
        self.lr = 0                 #TODO should not be fix during time
        #dev
        self.type = None
        self.auto = False #if it points to itself
        self.parent = None
        self.children = None
        #dev probabilities
        self.p_die = 0              #TODO how to handle neuron death ??
        self.p_disc_in = 0
        self.p_disc_out = 0

    def show(self):
        print('MATH')
        print("rho", self.rho)
        print("g", self.g)
        print("f", self.f)
        print("sigma", self.sigma)
        print("d_weight", self.d_weight)
        print("d_bias", self.d_bias)
        print("as_parent", self.as_parent)
        print("lr", self.lr)

        print('\nDEV')
        print("type", self.type)
        print("auto", self.auto)
        print("parent", self.parent)
        print("children", self.children)
        print("p_die", self.p_die)
        print("p_disc_in", self.p_disc_in)
        print("p_disc_out", self.p_disc_out)


    def setMath(self, m):
        pass

    def setDev(self, d):
        pass

    def random_function(self):
        b = np.random.normal() * 2
        p = [0] * 5
        for i in range(5):
            p[i] = -0.5 + 0.25 * i + np.random.normal() * 0.5
        return (b,) + tuple(p)

    def random(self):
        #math
        self.rho = self.random_function()
        self.f = self.random_function()
        self.g = self.random_function()
        self.sigma = self.random_function()

        self.d_weight = (np.random.normal(), np.random.normal(1, 1))
        self.d_bias = (np.random.normal(), np.random.normal(1, 1))

        self.as_parent = np.random.choice([True, False], size=6, replace=True, p=[0.5, 0.5])

        self.lr = np.random.gamma(10, 0.005) #10 and 0.05 * 1/10

        #dev
        self.type = Type.random()

        self.auto = np.random.choice([True, False], p=[0.1, 0.9])

        self.p_die = np.random.rand()
        self.p_disc_in = np.random.rand()
        self.p_disc_out = np.random.rand()

    def connect_child(self, c):
        self.children = not None

    def connect_parent(self, c):
        self.parent = c

    def setRoot(self):
        self.parent = -1

class Dna(jr.jsonreader):
    def __init__(self):
        self.json = None
        self.file = None
        self.dict = None
        self.meta = None #meta parameters for mutation

    def makeDna(self):
        if self.json == None:
            return
        pass

    def random(self):
        self.dict = {}
        nb_element = np.random.randint(50, 1000)

        #init var for tree construction
        queue = -1 #node that has one child and needs a second one
        leaf = [0]

        #init root
        el = Element()
        el.random()
        el.setRoot()
        self.dict[0] = el
        for i in range(1, nb_element):
            #si on a choisi un parent alors on lui mets systématiquement un deuxième enfant
            if queue == -1:
                p = np.random.choice(leaf)
                leaf.remove(p)
                queue = p
            else:
                p = queue
                queue = -1
            el = Element(i)
            el.random()
            el.connect_parent(p)
            self.dict[p].connect_child(i)

            leaf.append(i)

class DnaHandler:
    def __init__(self):
        pass

    def fromFile(self, f):
        dna = Dna()
        dna.loadFile(f)
        dna.makeDna()
        return dna

    def new(self):
        dna = Dna()
        dna.random()
        return dna

    def makeEntity(self, dna):
        e = entity()
        return e

    def mutate(self, dna):
        return dna


