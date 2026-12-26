#! /usr/bin/python
import random,argparse,sys
parser = argparse.ArgumentParser()
import numpy as np
# import pulp

class Decoder():
    def __init__(self, path):
        self.path = path
        self.input1 = []
        self.input = []

        self.actions = [0, 1, 2, 10, 3, 10, 4]

        # Read states file
        
        with open(self.path) as f:
            for line in f.readlines():
                self.input1.append(line)

        for line in self.input1:
            line = line.split()
            self.input.append(self.actions[int(line[1])])

        self.pad = np.zeros(452)
        self.input = np.append(self.input, self.pad)
        for i in range(902):
            print(int(self.input[i]))
        
if __name__ == "__main__":
    # parser.add_argument("--value-policy",type=str)
    parser.add_argument("--policy",type=str)
    args = parser.parse_args()

    Decoder(args.policy)



    


