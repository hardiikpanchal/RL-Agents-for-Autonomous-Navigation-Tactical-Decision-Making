from importlib.resources import path
from gym_driving.assets.car import *
from gym_driving.envs.environment import *
from gym_driving.envs.driving_env import *
from gym_driving.assets.terrain import *

import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"

import time
import pygame, sys
from pygame.locals import *
import random
import math
import argparse

# Do NOT change these values
TIMESTEPS = 1000
FPS = 30
NUM_EPISODES = 10

class Task1():

    def __init__(self):
        """
        Can modify to include variables as required
        """

        super().__init__()

    def next_action(self, state):
        """
        Input: The current state
        Output: Action to be taken
        TO BE FILLED
        """

        # Replace with your implementation to determine actions to be taken
        dx = abs(state[0] - 350)
        dy = abs(state[1] - 0)

        desired_angle = math.atan(dy/dx)*180/math.pi
        x = state[0]
        y = state[1]

        # print("desired_angle ", desired_angle)
        # print("Heading Angle", state[3])
        # print("x ", x)
        # print("y", y)

        if(y > 0):
            abs_diff = abs(state[3] - (360 - desired_angle))
            abs_diff = min(abs_diff, 360 - abs_diff)
            diff2 = state[3] - (360 - desired_angle)
        else:
            abs_diff = abs(state[3] - desired_angle)
            abs_diff = min(abs_diff, 360 - abs_diff)
            diff2 = state[3] - desired_angle

        if(y > 0): 
            if(abs_diff >= 3):
                if(state[3] + desired_angle > 180 and state[3] + desired_angle < 360):
                    action_steer = 2
                    action_acc = 2
                else:
                    action_steer = 0
                    action_acc = 2
            else:
                action_steer = 1
                action_acc = 4

        else:
            if(abs_diff >= 3):
                if(diff2 > 0 and diff2 < 180):
                    action_steer = 0
                    action_acc = 2
                else:
                    action_steer = 2
                    action_acc = 2
            else:
                action_steer = 1
                action_acc = 4

        action = np.array([action_steer, action_acc])  

        return action

    def controller_task1(self, config_filepath=None, render_mode=False):
        """
        This is the main controller function. You can modify it as required except for the parts specifically not to be modified.
        Additionally, you can define helper functions within the class if needed for your logic.
        """
    
        ######### Do NOT modify these lines ##########
        pygame.init()
        fpsClock = pygame.time.Clock()

        if config_filepath is None:
            config_filepath = '../configs/config.json'

        simulator = DrivingEnv('T1', render_mode=render_mode, config_filepath=config_filepath)

        time.sleep(3)
        ##############################################

        # e is the number of the current episode, running it for 10 episodes
        for e in range(NUM_EPISODES):
        
            ######### Do NOT modify these lines ##########
            
            # To keep track of the number of timesteps per epoch
            cur_time = 0

            # To reset the simulator at the beginning of each episode
            state = simulator._reset()
            
            # Variable representing if you have reached the road
            road_status = False
            ##############################################
            flag = False
            # The following code is a basic example of the usage of the simulator
            for t in range(TIMESTEPS):
                
                dx = abs(state[0] - 350)
                dy = abs(state[1] - 0)

                desired_angle = math.atan(dy/dx)*180/math.pi
                x = state[0]
                y = state[1]

                # print("desired_angle ", desired_angle)
                # print("Heading Angle", state[3])
                # print("Velocity", state[2])
                # print("x ", x)
                # print("y", y)
                
                if(y > 0):
                    if(abs(state[3] - (360 - desired_angle)) < 3):
                        flag = True
                    else:
                        flag = False
                    #################
                    diff_abs = abs(state[3] - (360 - desired_angle))
                    diff_abs = min(diff_abs, 360 - diff_abs)
                    diff = state[3] - (360 - desired_angle)
                else:
                    if(abs(state[3] - desired_angle) < 3):
                        flag = True
                    else:
                        flag = False
                    #################
                    diff_abs = abs(state[3] - desired_angle)
                    diff_abs = min(diff_abs, 360 - diff_abs)
                    diff = state[3] - desired_angle
                
                # Checks for quit
                if render_mode:
                    for event in pygame.event.get():
                        if event.type == QUIT:
                            pygame.quit()
                            sys.exit()
                
                if(flag):
                    
                    if(diff_abs > 1.5):
                        if(diff > 0):
                            action = np.array([0, 4])
                            state, reward, terminate, reached_road, info_dict = simulator._step(action)
                        else:
                            action = np.array([2, 4])
                            state, reward, terminate, reached_road, info_dict = simulator._step(action)
                    else:
                        action = np.array([1, 4])
                        state, reward, terminate, reached_road, info_dict = simulator._step(action)
                            
                else:

                    action = self.next_action(state)
                    state, reward, terminate, reached_road, info_dict = simulator._step(action)

                fpsClock.tick(FPS)

                cur_time += 1

                if terminate:
                    road_status = reached_road
                    break

            # Writing the output at each episode to STDOUT
            print(str(road_status) + ' ' + str(cur_time))

class Task2():

    def __init__(self):
        """
        Can modify to include variables as required
        """

        super().__init__()

    def next_action(self, state):
        """
        Input: The current state
        Output: Action to be taken
        TO BE FILLED

        You can modify the function to take in extra arguments and return extra quantities apart from the ones specified if required
        """

        # Replace with your implementation to determine actions to be taken
        action_steer = 1
        action_acc = 2

        action = np.array([action_steer, action_acc])  

        return action

    def controller_task2(self, config_filepath=None, render_mode=False):
        """
        This is the main controller function. You can modify it as required except for the parts specifically not to be modified.
        Additionally, you can define helper functions within the class if needed for your logic.
        """
        
        ################ Do NOT modify these lines ################
        pygame.init()
        fpsClock = pygame.time.Clock()

        if config_filepath is None:
            config_filepath = '../configs/config.json'

        time.sleep(3)
        ###########################################################

        # e is the number of the current episode, running it for 10 episodes
        for e in range(NUM_EPISODES):

            ################ Setting up the environment, do NOT modify these lines ################
            # To randomly initialize centers of the traps within a determined range
            ran_cen_1x = random.randint(120, 230)
            ran_cen_1y = random.randint(120, 230)
            ran_cen_1 = [ran_cen_1x, ran_cen_1y]

            ran_cen_2x = random.randint(120, 230)
            ran_cen_2y = random.randint(-230, -120)
            ran_cen_2 = [ran_cen_2x, ran_cen_2y]

            ran_cen_3x = random.randint(-230, -120)
            ran_cen_3y = random.randint(120, 230)
            ran_cen_3 = [ran_cen_3x, ran_cen_3y]

            ran_cen_4x = random.randint(-230, -120)
            ran_cen_4y = random.randint(-230, -120)
            ran_cen_4 = [ran_cen_4x, ran_cen_4y]

            ran_cen_list = [ran_cen_1, ran_cen_2, ran_cen_3, ran_cen_4]            
            eligible_list = []

            # To randomly initialize the car within a determined range
            for x in range(-300, 300):
                for y in range(-300, 300):

                    if x >= (ran_cen_1x - 110) and x <= (ran_cen_1x + 110) and y >= (ran_cen_1y - 110) and y <= (ran_cen_1y + 110):
                        continue

                    if x >= (ran_cen_2x - 110) and x <= (ran_cen_2x + 110) and y >= (ran_cen_2y - 110) and y <= (ran_cen_2y + 110):
                        continue

                    if x >= (ran_cen_3x - 110) and x <= (ran_cen_3x + 110) and y >= (ran_cen_3y - 110) and y <= (ran_cen_3y + 110):
                        continue

                    if x >= (ran_cen_4x - 110) and x <= (ran_cen_4x + 110) and y >= (ran_cen_4y - 110) and y <= (ran_cen_4y + 110):
                        continue

                    eligible_list.append((x,y))

            simulator = DrivingEnv('T2', eligible_list, render_mode=render_mode, config_filepath=config_filepath, ran_cen_list=ran_cen_list)
        
            # To keep track of the number of timesteps per episode
            cur_time = 0

            # To reset the simulator at the beginning of each episode
            state = simulator._reset(eligible_list=eligible_list)
            ###########################################################

            # The following code is a basic example of the usage of the simulator
            road_status = False
            flag = False
            flag1 = False
            flag2 = False
            issue = False
            alright = True

            x1_L = ran_cen_1x - 80
            x1_H = ran_cen_1x + 80
            x2_L = ran_cen_2x - 80
            x2_H = ran_cen_2x + 80
            x3_L = ran_cen_3x - 80
            x3_H = ran_cen_3x + 80
            x4_L = ran_cen_4x - 80
            x4_H = ran_cen_4x + 80
            y1 = ran_cen_1y + 80
            y2 = ran_cen_2y - 80
            y3 = ran_cen_3y + 80
            y4 = ran_cen_4y - 80
                
            for t in range(TIMESTEPS):
        
                x = state[0]
                y = state[1]

                # print("Heading Angle", state[3])
                # print("Velocity", state[2])
                # print("x ", x)
                # print("y ", y)

                #######################

                if(issue == False):
                    if(x > 0 and y > 0):
                        if(x > x1_L and x < x1_H and y > y1):
                            issue = True
                            alright = False

                    elif(x > 0 and y < 0):
                        if(x > x2_L and x < x2_H and y < y2):
                            issue = True
                            alright = False

                    elif(x < 0 and y > 0):
                        if(x < x3_L and x > x3_H and y > y3):
                            issue = True
                            alright = False

                    else:
                        if(x < x4_L and x > x4_H and y < y4):
                            issue = True
                            alright = False
                
                #############################

                if(issue == True):
                    if(x > 0 and abs(state[3] - 180) >= 3):
                        if(state[3] > 180):
                            action = np.array([0, 2])
                        else:
                            action = np.array([2, 2])
                    
                    elif(x < 0 and abs(state[3]) >= 3):
                        action = np.array([0, 2])

                    else:
                        if(abs(x) > 30):
                            action = np.array([1, 3])
                        else:
                            if(state[2] > 0):
                                action = np.array([1, 0])
                            else:
                                action = np.array([1, 2])

                    if(abs(x) < 30):
                        alright = True
                else:

                    alright = True

                

                ################################
                # print("Heading Angle", state[3])
                # print("Velocity", state[2])
                # print("x ", x)
                # print("y ", y)
                # print("alright", alright)
                # print("issue", issue)

                if(alright == True):
                    if(y > 0):
                        desired_angle = 270
                    else:
                        desired_angle = 90

                    if(abs(state[3] - desired_angle) < 3):
                        flag = True

                    if(abs(y) <= 30):
                        flag1 = True

                    if(abs(state[3]) < 3):
                        flag2 = True

                    #################################

                    if(abs(state[3] - desired_angle) >= 3 and flag == False):
                    
                        if(y > 0):
                            if(state[3] >= 90 and state[3] <= 270):
                                action = np.array([2, 2])
                            else:
                                action = np.array([0, 2])

                        else:
                            if(state[3] >= 90 and state[3] <= 270):
                                action = np.array([0, 2])
                            else:
                                action = np.array([2, 2])

                    elif(flag1 == False):
                        if(abs(y) > 30):
                            action = np.array([1, 3])
                        else:
                            if(state[2] > 0):
                                action = np.array([1, 0])
                            else:
                                action = np.array([1, 2])

                    elif(abs(state[3]) >= 3):
                        if(state[3] > 180):
                            action = np.array([2, 2])
                        else:
                            action = np.array([0, 2])

                    else:
                        action = np.array([1, 4])
                
                # Checks for quit
                if render_mode:
                    for event in pygame.event.get():
                        if event.type == QUIT:
                            pygame.quit()
                            sys.exit()

                state, reward, terminate, reached_road, info_dict = simulator._step(action)
                
                fpsClock.tick(FPS)

                cur_time += 1

                if terminate:
                    road_status = reached_road
                    break

            print(str(road_status) + ' ' + str(cur_time))


if __name__ == '__main__':

    parser = argparse.ArgumentParser()
    parser.add_argument("-c", "--config", help="config filepath", default=None)
    parser.add_argument("-t", "--task", help="task number", choices=['T1', 'T2'])
    parser.add_argument("-r", "--random_seed", help="random seed", type=int, default=0)
    parser.add_argument("-m", "--render_mode", action='store_true')
    parser.add_argument("-f", "--frames_per_sec", help="fps", type=int, default=30) # Keep this as the default while running your simulation to visualize results
    args = parser.parse_args()

    config_filepath = args.config
    task = args.task
    random_seed = args.random_seed
    render_mode = args.render_mode
    fps = args.frames_per_sec

    FPS = fps

    random.seed(random_seed)
    np.random.seed(random_seed)

    if task == 'T1':
        
        agent = Task1()
        agent.controller_task1(config_filepath=config_filepath, render_mode=render_mode)

    else:

        agent = Task2()
        agent.controller_task2(config_filepath=config_filepath, render_mode=render_mode)
