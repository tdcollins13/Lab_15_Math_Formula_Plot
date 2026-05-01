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

# Import necessary modules/libraries
import matplotlib.pyplot as plt
import math


class FlowerPlot:
    """Creates a figure that displays a flower-like plot of the math formula 
    radius = theta*sin(4*theta) using polar coordinates (where radius is the 
    distance from origin at any angle)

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
        figure (Figure): The image containing the flower plot
        graph (Axes): The plot of the defined math formula with labels and 
            other formatting
    """
    def __init__(self, revolutions: int = 5):
        # Initialize attributes
        self.revolutions = revolutions
        self.num_points: int = revolutions * 360
        self.plot_points: list = range(1, (self.num_points+1))
        self.x_values: list = [0]
        self.y_values: list = [0]

        # Calculate and plot formula values
        self.calc_values()
        self.figure, self.graph = plt.subplots(facecolor='lightskyblue')
        self.format_plot()

        # Save and display generated plot as an image
        plt.savefig('Lab15_flower_plot.png')
        plt.show()
        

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


    def format_plot(self):
        """Formats the appearance of the polar coordinate flower plot"""
        # Plot formula with gridlines and title
        self.graph.plot(self.x_values, self.y_values, color='purple')
        plt.grid(True)
        self.graph.set_title('Polar Coordinates 8-Petal Flower', fontsize=20)
        # Format titles and boundaries of axes
        self.graph.set_xlabel('X-Coordinates', fontsize=10)
        self.graph.set_xlim([-30, 30])
        self.graph.set_ylabel('Y-Coordinates', fontsize=10)
        self.graph.set_ylim([-30, 30])



# Call methods of above class when program is run
if __name__ == '__main__':
    flower = FlowerPlot()