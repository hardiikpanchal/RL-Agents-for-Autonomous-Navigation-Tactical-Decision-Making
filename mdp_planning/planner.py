#! /usr/bin/python
import random,argparse,sys
parser = argparse.ArgumentParser()
import numpy as np
import pulp

class MDP_solver():
    def __init__(self, path, policy, flag):
        self.path = path
        self.policy = policy
        self.flag = flag
        self.input1 = []
        self.input = []
        self.s1 = []
        self.s2 = []
        self.ac =[]
        self.r = []
        self.p = []
        # self.terminal = []
        self.threshold = 1e-10
        with open(self.path) as f:
            for line in f.readlines():
                self.input1.append(line)

        for line in self.input1:
            line = line.split()
            self.input.append(line)
        self.n = len(self.input)
        self.no_of_states = int(self.input[0][1])
        self.no_of_actions = int(self.input[1][1])
        self.gamma = np.float64(self.input[self.n - 1][1])
        self.mdptype = self.input[self.n - 2][1] 
        self.actions = [j for j in range(self.no_of_actions)]
        
        for i in range(3, self.n - 2):
            x = self.input[i]
            self.s1.append(int(x[1]))
            self.ac.append(int(x[2]))
            self.s2.append(int(x[3]))
            self.r.append(np.float64(x[4]))
            self.p.append(np.float64(x[5]))
        self.s1 = np.array(self.s1)
        self.s2 = np.array(self.s2)
        self.ac = np.array(self.ac)
        self.r = np.array(self.r)
        self.p = np.array(self.p)

        self.p1 = np.zeros([self.no_of_states, self.no_of_actions, self.no_of_states])
        self.r1 = np.zeros([self.no_of_states, self.no_of_actions, self.no_of_states])
        for i in range(self.n - 5):
            self.p1[self.s1[i]][self.ac[i]][self.s2[i]] += self.p[i]
            self.r1[self.s1[i]][self.ac[i]][self.s2[i]] = self.r[i]

        self.available = [ [] for _ in range(int(self.no_of_states)) ]
        for i in range(self.n - 5):
            self.available[self.s1[i]].append(i)

        self.valid_states = [j for j in range(self.no_of_states)]
        self.valid_states = np.array(self.valid_states)

        if flag: # Doing policy evaluation if flag is set
            self.input2 = []
            self.input_policy = []

            with open(self.policy) as f:
                for line in f.readlines():
                    self.input2.append(line)

            for line in self.input2:
                line = line.split()
                self.input_policy.append(int(line[0]))
    
    def vi(self):
        
        V = np.zeros(self.no_of_states)
        diff = np.zeros(self.no_of_states)
        pi = np.zeros(self.no_of_states)
        while(True):
            Vt = np.zeros(self.no_of_states)
            for i in range(self.no_of_states):
                ans = np.zeros(self.no_of_actions)
                
                for k in range(len(self.available[i])):
                    j = self.available[i][k]
                    
                    x = V[self.s2[j]]
                    ans[self.ac[j]] += (self.p[j])*(self.r[j] + self.gamma*x)
                    
                pi[i] = int(np.argmax(ans)) 
                Vt[i] = np.max(ans)
            diff = np.abs(np.subtract(V, Vt))

            V = Vt
            if(np.max(diff) < self.threshold):
                break
        V = np.round(V, 6)
        for i in range(self.no_of_states):
            print(V[i], pi[i])

    def lp(self):
        
        v = pulp.LpVariable.dicts("v", (range (self.no_of_states)), cat = "Continuous") # the variables
        prob = pulp.LpProblem("MDP", pulp.LpMaximize) # maximize the objective function
        prob += pulp.lpSum([-v[i] for i in range(self.no_of_states)]) # defines the objective function
        
        for i in range(self.no_of_states):
            for a in range(self.no_of_actions):
                prob += v[i] >= pulp.lpSum([self.p1[i][a][j]*(self.r1[i][a][j] + self.gamma*v[j]) for j in range(self.no_of_states)])
                
        prob.solve(pulp.PULP_CBC_CMD(msg = 0))
        V = np.zeros(self.no_of_states)
        PI = np.zeros(self.no_of_states)
        for s in range(self.no_of_states):
            V[s] = v[s].varValue
        

        for i in range(self.no_of_states):
            actions = []
            for a in range(self.no_of_actions):
                x = 0
                for j in range(self.no_of_states):
                    x += self.p1[i][a][j]*(self.gamma*V[j] + self.r1[i][a][j])
                actions.append(x)
            PI[i] = int(np.argmax(actions))
        V = np.round(V, 6)

        for i in range(self.no_of_states):
            print(V[i], PI[i])

    def hpi(self): 
        pi = [0 for s in range(self.no_of_states)]
        V = [0 for s in range(self.no_of_states)]
        Q = np.zeros([self.no_of_states, self.no_of_actions])
        states = range(self.no_of_states)
        actions = range(self.no_of_actions)
        
        while(True):
            optimal_policy_found = True
            
            # Evaluating the policy
            while(True):

                max_diff = 0 
                for s in self.valid_states:
                    val = 0 
                    for s_next in self.valid_states:
                        val += self.p1[s][pi[s]][s_next]*(self.gamma*V[s_next] + self.r1[s][pi[s]][s_next])
                    max_diff = max(max_diff, abs(val - V[s]))
                    V[s] = val
                if max_diff < self.threshold:
                    break  
            
            # Imroving the Policy
            for s in self.valid_states:
                val_max = V[s]
                for a in actions:
                    Q[s][a] = 0
                    for s_next in self.valid_states:
                        Q[s][a] += self.p1[s][a][s_next]*(self.gamma*V[s_next] + self.r1[s][a][s_next])

                    if Q[s][a] > val_max and pi[s] != a:
                        pi[s] = a
                        val_max = Q[s][a]
                        optimal_policy_found = False
                        
            if optimal_policy_found:
                break
        
        # Computing the value function for the final improved policy
        for s in self.valid_states:
            val = 0
            for s_next in self.valid_states:
                val += self.p1[s][pi[s]][s_next]*(self.gamma*V[s_next] + self.r1[s][pi[s]][s_next])
            V[s] = val  
        V = np.round(V, 6)
        for i in states:
            print(V[i], pi[i])
        
    def policy_evaluation(self):
                    
        V = np.zeros(self.no_of_states)
        while(True):
            max_diff = 0 
            for s in self.valid_states:
                val = 0 
                for s_next in self.valid_states:
                    val += self.p1[s][self.input_policy[s]][s_next]*(self.gamma*V[s_next] + self.r1[s][self.input_policy[s]][s_next])
                max_diff = max(max_diff, abs(val - V[s]))
                V[s] = val
            if(max_diff < self.threshold):
                break
        V = np.round(V, 6)

        for i in range(self.no_of_states):
            print(V[i], self.input_policy[i])
            
if __name__ == "__main__":
    parser.add_argument("--mdp",type=str)
    parser.add_argument("--algorithm",type=str,default="vi")
    parser.add_argument("--policy",type=str)

    args = parser.parse_args()

    if(args.policy != None):
        k = MDP_solver(args.mdp, args.policy, True)
        k.policy_evaluation()
    else:
        k = MDP_solver(args.mdp, None, False)
        if(args.algorithm == "vi"):
            k.vi()
        elif(args.algorithm == "hpi"):
            k.hpi()
        elif(args.algorithm == "lp"):
            k.lp()
        else:
            k.lp()