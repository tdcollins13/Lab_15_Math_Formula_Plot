"""
File Name: Lab15_TylerCollins-1.py
Author: Tyler D. Colins
Date: 5/1/2026

Purpose:
"""

import matplotlib.pyplot as plt
import math


class FlowerPlot:
    """
    """
    def __init__(self, revolutions=5):
        self.revolutions = revolutions
        self.num_points = revolutions * 360
        self.x_values = [0]
        self.y_values = [0]

        # Extract the following code into methods
        graph_points = range(1, (self.num_points+1))
        for point in graph_points:
            theta_radians = math.radians(point)
            radius = theta_radians * math.sin(4*theta_radians)
            x = radius * math.cos(theta_radians)
            y = radius * math.sin(theta_radians)
            self.x_values.append(x)
            self.y_values.append(y)

        figure, graph = plt.subplots()
        graph.plot(self.x_values, self.y_values)
        plt.show()



if __name__ == '__main__':
    flower = FlowerPlot()