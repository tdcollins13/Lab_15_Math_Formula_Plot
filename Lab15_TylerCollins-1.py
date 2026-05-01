"""
File Name: Lab15_TylerCollins-1.py
Author: Tyler D. Colins
Date: 5/1/2026

Purpose: The purpose of this program is to utilize pyplot within the matplotlib 
library to generate a formatted figure that displays the plot of an atypical 
math formula. The specific math formula plotted in this program is represented 
by the equation radius = theta*sin(4*theta), which generates a plot that looks 
like a flower with 8 petals.
"""

import matplotlib.pyplot as plt
import math


class FlowerPlot:
    """Creates a figure that displays a flower-like plot of the math formula 
    radius = theta*sin(4*theta) using polar coordinates

    Args:
        revolutions (int): Represents the number of revolutions made by the 
            formula to build the flower petals (visualized as the number of 
            lines/layers within each flower petal)

    Attributes:
        num_points (int): The number of points used to generate the plot. Each 
            point is representative of the math formula's output value/plot at 
            an integer degree of rotation (1-360)
        plot_points (list): A list whose values correspond to individual plot 
            points. The length of this list represents the total degrees of 
            rotation used to graph the entire plot
        x_values (list): Contains the x-coordinates of each of the plot points 
            used to visualize the formula
        y_values (list): Contains the y-coordinates of each of the plot points 
            used to visualize the formula
    """
    def __init__(self, revolutions: int = 5):
        self.revolutions = revolutions
        self.num_points: int = revolutions * 360
        self.plot_points: list = range(1, (self.num_points+1))
        self.x_values: list = [0]
        self.y_values: list = [0]

        # Calculate and plot formula values
        self.calc_values()
        self.plot_values()


    def calc_values(self):
        """Uses math formula to calculate the x and y coordinates of each point
        to be plotted within the generated figure"""
        for point in self.plot_points:
            # Convert individual points (degrees) to radians
            theta_radians = math.radians(point)
            # Calculate coordinates of points using formula
            radius = theta_radians * math.sin(4*theta_radians)
            point_x_coord = radius * math.cos(theta_radians)
            point_y_coord = radius * math.sin(theta_radians)
            # Append coordinates to lists for plotting
            self.x_values.append(point_x_coord)
            self.y_values.append(point_y_coord)

    
    def plot_values(self):
        """Plot formula using calculated coordinate values"""
        figure, graph = plt.subplots()
        graph.plot(self.x_values, self.y_values)
        plt.show()


if __name__ == '__main__':
    flower = FlowerPlot()