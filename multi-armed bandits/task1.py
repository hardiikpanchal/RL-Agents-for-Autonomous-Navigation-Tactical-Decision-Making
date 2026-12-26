"""
NOTE: You are only allowed to edit this file between the lines that say:
    # START EDITING HERE
    # END EDITING HERE

This file contains the base Algorithm class that all algorithms should inherit
from. Here are the method details:
    - __init__(self, num_arms, horizon): This method is called when the class
        is instantiated. Here, you can add any other member variables that you
        need in your algorithm.
    
    - give_pull(self): This method is called when the algorithm needs to
        select an arm to pull. The method should return the index of the arm
        that it wants to pull (0-indexed).
    
    - get_reward(self, arm_index, reward): This method is called just after the 
        give_pull method. The method should update the algorithm's internal
        state based on the arm that was pulled and the reward that was received.
        (The value of arm_index is the same as the one returned by give_pull.)

We have implemented the epsilon-greedy algorithm for you. You can use it as a
reference for implementing your own algorithms.
"""

import numpy as np
import math
# Hint: math.log is much faster than np.log for scalars

class Algorithm:
    def __init__(self, num_arms, horizon):
        self.num_arms = num_arms
        self.horizon = horizon
    
    def give_pull(self):
        raise NotImplementedError
    
    def get_reward(self, arm_index, reward):
        raise NotImplementedError

# Example implementation of Epsilon Greedy algorithm
class Eps_Greedy(Algorithm):
    def __init__(self, num_arms, horizon):
        super().__init__(num_arms, horizon)
        # Extra member variables to keep track of the state
        self.eps = 0.1
        self.counts = np.zeros(num_arms)
        self.values = np.zeros(num_arms)
    
    def give_pull(self):
        if np.random.random() < self.eps:
            return np.random.randint(self.num_arms)
        else:
            return np.argmax(self.values)
    
    def get_reward(self, arm_index, reward):
        self.counts[arm_index] += 1
        n = self.counts[arm_index]
        value = self.values[arm_index]
        new_value = ((n - 1) / n) * value + (1 / n) * reward
        self.values[arm_index] = new_value


# START EDITING HERE
# You can use this space to define any helper functions that you need
def binary_search(a, c):
    l = a
    r = 1
    h = 1e-9
    mid = (l + r)/2
    while (r - l) > 1e-4:
        mid = (l + r)/2
        y = a*(math.log((a/(mid + h)) + h)) + (1 - a)*(math.log(((1 - a)/(1 - mid + h)) + h)) - c
        if(abs(y) < 1e-4):
            return mid
        elif(y < 0):
            l = mid
        else:
            r = mid

    return l

# END EDITING HERE

class UCB(Algorithm):
    def __init__(self, num_arms, horizon):
        super().__init__(num_arms, horizon)
        # You can add any other variables you need here
        # START EDITING HERE
        self.ucb = np.zeros(num_arms)
        self.counts = np.zeros(num_arms)
        self.arm_reward = np.zeros(num_arms)
        self.time = 0
        # END EDITING HERE
    
    def give_pull(self):
        # START EDITING HERE
        self.time += 1
        if(self.time <= self.num_arms):
            return self.time - 1
        return np.argmax(self.ucb)
        # END EDITING HERE
    
    def get_reward(self, arm_index, reward):
        # START EDITING HERE
        self.counts[arm_index] += 1
        n = self.counts[arm_index]
        if(self.time <= self.num_arms):
            x = self.arm_reward[arm_index] + math.sqrt(2*math.log(self.time)/self.counts[arm_index])
            self.ucb[arm_index] = x
        else :
            self.ucb = self.arm_reward + np.sqrt((2*math.log(self.time))/self.counts)
            
        value = self.arm_reward[arm_index]
        new_value = ((n - 1) / n) * value + (1 / n) * reward
        self.arm_reward[arm_index] = new_value
        # END EDITING HERE

class KL_UCB(Algorithm):
    def __init__(self, num_arms, horizon):
        super().__init__(num_arms, horizon)
        # You can add any other variables you need here
        # START EDITING HERE
        self.klucb = np.zeros(num_arms)
        self.counts = np.zeros(num_arms)
        self.arm_reward = np.zeros(num_arms)
        self.time = 0
        # END EDITING HERE
    
    def give_pull(self):
        # START EDITING HERE
        if(self.time < self.num_arms):
            return self.time
        else:
            for i in range(self.num_arms):
                c = (math.log(self.time) + 3*math.log(math.log(self.time)))/self.counts[i] 
                self.klucb[i] = binary_search(self.arm_reward[i], c)
        
            return np.argmax(self.klucb)
        # END EDITING HERE
    
    def get_reward(self, arm_index, reward):
        # START EDITING HERE
        self.counts[arm_index] += 1
        n = self.counts[arm_index]
                
        value = self.arm_reward[arm_index]
        new_value = ((n - 1) / n) * value + (1 / n) * reward
        self.arm_reward[arm_index] = new_value
        self.time += 1
        # END EDITING HERE


class Thompson_Sampling(Algorithm):
    def __init__(self, num_arms, horizon):
        super().__init__(num_arms, horizon)
        # You can add any other variables you need here
        # START EDITING HERE
        self.success = np.zeros(num_arms)
        self.failure = np.zeros(num_arms)
        self.counts = np.zeros(num_arms)
        self.values = np.zeros(num_arms)
        self.beta_distr = np.zeros(num_arms)
        self.beta_distr = np.random.beta(self.success + 1, self.failure + 1)
        # END EDITING HERE
    
    def give_pull(self):
        # START EDITING HERE
        return np.argmax(self.beta_distr)
        # END EDITING HERE
    
    def get_reward(self, arm_index, reward):
        # START EDITING HERE
        self.counts[arm_index] += 1
        n = self.counts[arm_index]

        if reward == 1:
            self.success[arm_index] += 1    
        else:
            self.failure[arm_index] += 1

        self.beta_distr = np.random.beta(self.success + 1, self.failure + 1)
        value = self.values[arm_index]
        new_value = ((n - 1) / n) * value + (1 / n) * reward
        self.values[arm_index] = new_value
        # END EDITING HERE
