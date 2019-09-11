import numpy as np
import json


class jsonreader:
    def __init__(self):
        pass

    def loadFile(self, f):
        ref = open(f, 'r')
        return json.load(ref)

    def exportFile(self, obj, name):
        x = json.dumps(obj)
        f = open(name, "w")
        f.write(x)
        f.close()
