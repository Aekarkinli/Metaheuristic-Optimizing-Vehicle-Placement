# -*- coding: utf-8 -*-
"""
This script implements parking space optimization using the Harris Hawks Optimization (HHO) algorithm.
For each repetition, the best solution is saved as shapefiles and figures with distinct filenames in both relative and original coordinates.
Visualizations exclude coordinate system/scale information, increase font sizes, and depict the Citroën Ami vehicle in a colorblind-friendly orange hue ("#D55E00").
Algorithm iteration outputs are printed every 50 iterations for monitoring progress.
When progressing from fewer to more vehicles, if a trial for a specific vehicle count fails (feasible=False), higher vehicle counts within that repetition are not attempted (the loop terminates).
However, cost and duration data for the infeasible trial are still recorded in the Excel output.
"""

import numpy as np
import matplotlib.pyplot as plt
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union
import shapefile
from matplotlib_scalebar.scalebar import ScaleBar
import time
import os
import pandas as pd
import random
import math

###############################
# User-Defined Parameters
###############################
# Paths to shapefiles
parking_shapefile = 'parking_area.shp'
occupied_shapefile = 'occupied_area.shp'

# Vehicle angle constraints (in degrees)
angle_min = 90
angle_max = 90

# Parameters for the HHO algorithm
population_size = 15   # Number of search agents
max_iterations = 3000  # Maximum number of iterations

# Output Excel file
output_excel = 'optimization_results_hho.xlsx'

# Vehicle dimensions (width, length) in meters
citroen_ami      = (1.69, 2.61)    # Citroën Ami
vw_crafter       = (2.73, 6.19)    # VW Crafter
standard_vehicle = (2.35, 5)       # Standard vehicle

# Cost threshold for feasible solutions
cost_threshold = 30

# Number of repetitions
num_repeats = 30

# Offset for vehicle count trials: starts from (max_possible - trial_offset)
trial_offset = 4

# Adjustment parameter for maximum possible vehicles
max_possibble_adjustment = 0

###############################
# Helper Functions
###############################

def read_shapefile(filename):
    """
    Reads a shapefile and returns a list of Polygon objects.
    Raises a FileNotFoundError if the specified file does not exist.
    """
    if not os.path.exists(filename):
        raise FileNotFoundError(f"ERROR: File '{filename}' not found!")
    sf = shapefile.Reader(filename)
    shapes = sf.shapes()
    return [Polygon(shape.points) for shape in shapes]

def rotate_and_place_rectangle(rect_width, rect_height, angle, pos):
    """
    Creates a rotated rectangle (Polygon) with specified width, height, angle, and position.
    """
    vertices = [
        [-rect_width / 2, -rect_height / 2],
        [ rect_width / 2, -rect_height / 2],
        [ rect_width / 2,  rect_height / 2],
        [-rect_width / 2,  rect_height / 2]
    ]
    R_mat = np.array([
        [np.cos(np.radians(angle)), -np.sin(np.radians(angle))],
        [np.sin(np.radians(angle)),  np.cos(np.radians(angle))]
    ])
    new_vertices = np.dot(R_mat, np.array(vertices).T).T + pos
    return Polygon(new_vertices)

def overlaps_percentage(rect1, rect2):
    """
    Calculates the percentage of overlap between two rectangles based on their intersection area.
    """
    intersection_area = rect1.intersection(rect2).area
    rect1_area = rect1.area
    return intersection_area / rect1_area if rect1_area > 0 else 0

def cost_function(x, mydata):
    """
    Computes the cost for a solution vector x.
    Parameters:
        x: Solution vector ([posX1, posY1, ..., posXn, posYn, angle1, ..., angleN])
        mydata: Tuple containing (num_rects, Parea, OccupiedUnion, vehicle_dims)
    Returns:
        Total cost based on penalties for placement outside the parking area and overlaps.
    """
    num_rects, Parea, OC_poly, vehicle_dims = mydata
    x = np.array(x)
    positions = x[:2 * num_rects].reshape(num_rects, 2)
    angles = x[2 * num_rects: 3 * num_rects]
    total_cost = 0
    placed_rects = []
    for i in range(num_rects):
        rect_width, rect_height = vehicle_dims[i]
        rect = rotate_and_place_rectangle(rect_width, rect_height, angles[i], positions[i])
        # Penalty for placement outside the parking area
        if not Parea.contains(rect):
            total_cost += 5000
        # Penalty for overlap with occupied areas
        overlap_occ = overlaps_percentage(rect, OC_poly)
        total_cost += 300 * overlap_occ
        # Penalty for overlap with previously placed vehicles
        for pr in placed_rects:
            overlap_with_rect = overlaps_percentage(rect, pr)
            total_cost += 300 * overlap_with_rect
        placed_rects.append(rect)
    return total_cost

def border_control(x, low, up):
    """
    Ensures variables remain within defined lower and upper bounds.
    """
    return np.clip(x, low, up)

###############################
# Levy Flight Helper
###############################
def levy(dim):
    """
    Generates a Lévy flight step for the specified dimension.
    """
    beta = 1.5
    sigma = (math.gamma(1+beta) * math.sin(math.pi*beta/2) /
             (math.gamma((1+beta)/2) * beta * 2**((beta-1)/2)))**(1/beta)
    u = np.random.randn(dim) * sigma
    v = np.random.randn(dim)
    step = u / (np.abs(v)**(1/beta))
    return step

###############################
# Harris Hawks Optimization (HHO) Algorithm
###############################
def algo_HHO(fnc, mydata, N, D, low, up, Max_iter):
    """
    Harris Hawks Optimization (HHO) Algorithm
    
    Parameters:
        fnc: Fitness function that evaluates a candidate solution (x, mydata) -> scalar
        mydata: Additional data used for fitness evaluation
        N: Number of search agents
        D: Problem dimension (length of solution vector)
        low, up: Lower and upper bounds for each dimension
        Max_iter: Maximum number of iterations
    
    Returns:
        Dictionary containing the global minimum fitness, best solution, and iteration history
    """
    lb = np.array(low, dtype=float)
    ub = np.array(up, dtype=float)
    # Initialize Harris hawks positions
    X = np.random.uniform(lb, ub, (N, D))
    # Rabbit (best solution) initialization
    Rabbit_Location = np.zeros(D)
    Rabbit_Energy = np.inf
    history = []

    for t in range(Max_iter):
        # Boundary check and fitness evaluation
        for i in range(N):
            X[i] = np.clip(X[i], lb, ub)
            fitness = fnc(X[i], mydata)
            if fitness < Rabbit_Energy:
                Rabbit_Energy = fitness
                Rabbit_Location = X[i].copy()

        E1 = 2 * (1 - (t / Max_iter))  # Escaping energy factor

        # Update hawks positions
        for i in range(N):
            Xi = X[i].copy()
            fitness_i = fnc(Xi, mydata)
            E0 = 2 * random.random() - 1
            Escaping_Energy = E1 * E0
            q = random.random()
            rand_idx = math.floor(N * random.random())
            X_rand = X[rand_idx]

            if abs(Escaping_Energy) >= 1:
                # Exploration phase
                if q < 0.5:
                    X[i] = X_rand - random.random() * np.abs(X_rand - 2 * random.random() * Xi)
                else:
                    X[i] = (Rabbit_Location - X.mean(axis=0)) - random.random() * ((ub - lb) * random.random() + lb)
            else:
                # Exploitation phase
                r = random.random()
                if r >= 0.5 and abs(Escaping_Energy) < 0.5:
                    # Hard besiege
                    X[i] = Rabbit_Location - Escaping_Energy * np.abs(Rabbit_Location - Xi)
                elif r >= 0.5 and abs(Escaping_Energy) >= 0.5:
                    # Soft besiege
                    Jump_strength = 2 * (1 - random.random())
                    X[i] = (Rabbit_Location - Xi) - Escaping_Energy * np.abs(Jump_strength * Rabbit_Location - Xi)
                elif r < 0.5 and abs(Escaping_Energy) >= 0.5:
                    # Soft besiege with Lévy dive
                    Jump_strength = 2 * (1 - random.random())
                    X1 = Rabbit_Location - Escaping_Energy * np.abs(Jump_strength * Rabbit_Location - Xi)
                    X1 = np.clip(X1, lb, ub)
                    if fnc(X1, mydata) < fitness_i:
                        X[i] = X1.copy()
                    else:
                        X2 = (Rabbit_Location - Escaping_Energy * np.abs(Jump_strength * Rabbit_Location - Xi)
                              + levy(D))
                        X2 = np.clip(X2, lb, ub)
                        if fnc(X2, mydata) < fitness_i:
                            X[i] = X2.copy()
                elif r < 0.5 and abs(Escaping_Energy) < 0.5:
                    # Hard besiege with Lévy dive
                    Jump_strength = 2 * (1 - random.random())
                    X1 = Rabbit_Location - Escaping_Energy * np.abs(Jump_strength * Rabbit_Location - X.mean(axis=0))
                    X1 = np.clip(X1, lb, ub)
                    if fnc(X1, mydata) < fitness_i:
                        X[i] = X1.copy()
                    else:
                        X2 = (Rabbit_Location - Escaping_Energy * np.abs(Jump_strength * Rabbit_Location - X.mean(axis=0))
                              + levy(D))
                        X2 = np.clip(X2, lb, ub)
                        if fnc(X2, mydata) < fitness_i:
                            X[i] = X2.copy()

        history.append((t+1, Rabbit_Energy))
        if (t+1) % 50 == 0 or t == 0:
            print(f"Iteration {t+1:4d} -> Best fitness: {Rabbit_Energy:.16f}")
        if Rabbit_Energy < cost_threshold:
            return {'gmin': Rabbit_Energy, 'gbest': Rabbit_Location, 'history': history}

    return {'gmin': Rabbit_Energy, 'gbest': Rabbit_Location, 'history': history}

###############################
# Main Script: Parking Optimization with HHO
###############################

script_start_time = time.time()

# Read shapefiles
Parea = read_shapefile(parking_shapefile)[0]
OCarea = read_shapefile(occupied_shapefile)

# Center parking area relative to its centroid
meanX, meanY = Parea.centroid.x, Parea.centroid.y
Parea = Polygon([(x - meanX, y - meanY) for x, y in Parea.exterior.coords])
OCarea = [Polygon([(x - meanX, y - meanY) for x, y in poly.exterior.coords]) for poly in OCarea]

# Visualization: Parking and Occupied Areas (Relative Coordinates)
plt.figure()
plt.plot(*Parea.exterior.xy, 'r', label='Parking Area')
unioned_OCarea = unary_union(OCarea)
if isinstance(unioned_OCarea, Polygon):
    plt.plot(*unioned_OCarea.exterior.xy, 'g', label='Occupied Area')
elif isinstance(unioned_OCarea, MultiPolygon):
    for poly in unioned_OCarea.geoms:
        plt.plot(*poly.exterior.xy, 'g', label='Occupied Area')
else:
    raise TypeError("Unexpected geometry type")
plt.legend()
plt.show()

# Identify the southern boundary: longest edge among points with lowest y-coordinates
sorted_points = sorted([(pt[1], idx) for idx, pt in enumerate(Parea.exterior.coords)])
south_indices = [idx for (_, idx) in sorted_points[:4]]
if len(south_indices) < 2:
    raise ValueError("Insufficient parking area coordinates.")

s1, s2, s3, s4 = south_indices[:4]
def distance(i, j):
    return np.hypot(Parea.exterior.coords[i][0] - Parea.exterior.coords[j][0],
                    Parea.exterior.coords[i][1] - Parea.exterior.coords[j][1])
d12 = distance(s1, s2)
d13 = distance(s1, s3)
d14 = distance(s1, s4)
if d12 >= d13 and d12 >= d14:
    south_idx_long1, south_idx_long2 = s1, s2
elif d13 >= d12 and d13 >= d14:
    south_idx_long1, south_idx_long2 = s1, s3
else:
    south_idx_long1, south_idx_long2 = s1, s4

dx = Parea.exterior.coords[south_idx_long2][0] - Parea.exterior.coords[south_idx_long1][0]
dy = Parea.exterior.coords[south_idx_long2][1] - Parea.exterior.coords[south_idx_long1][1]
angle = np.arctan2(dy, dx)

# Rotate parking area to align the longest edge horizontally
R = np.array([[np.cos(-angle), -np.sin(-angle)],
              [np.sin(-angle),  np.cos(-angle)]])
coords = np.array(Parea.exterior.coords)
new_coords = np.dot(R, coords.T).T
Parea = Polygon(new_coords)
OCarea = [Polygon(np.dot(R, np.array(poly.exterior.coords).T).T) for poly in OCarea]

# Visualization: Rotated Parking and Occupied Areas
plt.figure()
plt.plot(*Parea.exterior.xy, 'r', label='Parking Area')
unioned_OCarea = unary_union(OCarea)
if isinstance(unioned_OCarea, Polygon):
    plt.plot(*unioned_OCarea.exterior.xy, 'g', label='Occupied Area')
elif isinstance(unioned_OCarea, MultiPolygon):
    for poly in unioned_OCarea.geoms:
        plt.plot(*poly.exterior.xy, 'g', label='Occupied Area')
else:
    raise TypeError("Unexpected geometry type")
plt.legend()
plt.show()

# Calculate bounds of the rotated parking area
minX, minY_bound, maxX, maxY = Parea.bounds
centroidY = np.mean([pt[1] for pt in Parea.exterior.coords])
OCtotal_distance = sum([poly.bounds[2] - poly.bounds[0] for poly in OCarea])
Ptotal_distance = maxX - minX

# Estimate maximum vehicle count based on standard vehicle length
standard_vehicle_length = standard_vehicle[1]
max_possible = int((Ptotal_distance - OCtotal_distance) / standard_vehicle_length) + max_possibble_adjustment
if max_possible < 1:
    raise ValueError("Insufficient space to place any vehicles.")

# Vehicle count trials: from (max_possible - trial_offset) to max_possible
start_count = max(1, max_possible - trial_offset)

# Collect trial results and repetition summaries
trial_results = []
rep_summary = []

# Variables to track the overall best feasible solution (highest vehicle count)
overall_best = None
overall_history = None

# Repetition loop
for rep in range(1, num_repeats + 1):
    print(f"\n=== Repetition {rep} =========================")
    rep_best_solution = None  # Best feasible solution for this repetition
    
    # Trial loop: test increasing vehicle counts
    for vehicle_count in range(start_count, max_possible + 1):
        print(f"\n-- Trial: Trying with {vehicle_count} vehicles --")
        num_rects = vehicle_count
        
        # Define bounds for positions ([x, y], y fixed at centroidY) and angles for each vehicle
        lb = ([minX, centroidY] * num_rects) + ([angle_min] * num_rects)
        ub = ([maxX, centroidY] * num_rects) + ([angle_max] * num_rects)
        D = 3 * num_rects  # Solution vector dimension

        # Assign vehicle dimensions: first vehicle is Citroën Ami, second is VW Crafter, others are standard
        vehicle_dims = [standard_vehicle] * num_rects
        if num_rects >= 1:
            vehicle_dims[0] = citroen_ami
        if num_rects >= 2:
            vehicle_dims[1] = vw_crafter

        mydata = (num_rects, Parea, unioned_OCarea, vehicle_dims)
        
        trial_start = time.time()
        # Run HHO algorithm
        result = algo_HHO(cost_function, mydata, population_size, D, lb, ub, max_iterations)
        trial_end = time.time()
        elapsed = trial_end - trial_start
        best_cost = result['gmin']
        feasible = best_cost < cost_threshold

        # Record trial results for Excel output
        trial_results.append({
            'Repetition': rep,
            'Vehicle_Count': vehicle_count,
            'Elapsed_Time_s': elapsed,
            'Cost': best_cost,
            'Feasible': feasible
        })

        print(f"Trial completed: Elapsed time: {elapsed:.2f} s, Cost: {best_cost:.4f}, Feasible: {feasible}")

        # Update best solution for the repetition if feasible
        if feasible:
            rep_best_solution = {
                'repeat': rep,
                'vehicle_count': vehicle_count,
                'cost': best_cost,
                'time': elapsed,
                'params': result['gbest'],
                'vehicle_dims': vehicle_dims,
                'lb': lb, 'ub': ub,
                'D': D,
                'history': result['history']
            }
        
        # If infeasible, skip higher vehicle counts for this repetition
        if not feasible:
            print(f"Feasible=False for {vehicle_count} vehicles. Stopping further trials in repetition {rep}.")
            break

    # Process repetition results
    if rep_best_solution is not None:
        rep_summary.append({
            'Repetition': rep,
            'Max_Feasible_Vehicle_Count': rep_best_solution['vehicle_count'],
            'Cost': rep_best_solution['cost'],
            'Elapsed_Time_s': rep_best_solution['time']
        })
        # Update overall best solution (based on maximum vehicle count)
        if (overall_best is None) or (rep_best_solution['vehicle_count'] > overall_best['vehicle_count']):
            overall_best = rep_best_solution
            overall_history = rep_best_solution['history']
        
        # --------------------------- 
        # Visualization: Relative Coordinates
        # --------------------------- 
        best_params = rep_best_solution['params']
        vehicle_dims = rep_best_solution['vehicle_dims']
        num_rects = rep_best_solution['vehicle_count']
        
        plt.figure(figsize=(10, 8))
        x_parking, y_parking = Parea.exterior.xy
        plt.plot(x_parking, y_parking, 'k-', linewidth=2, label='Parking Area')
        
        unioned_OC = unioned_OCarea
        if isinstance(unioned_OC, Polygon):
            plt.plot(*unioned_OC.exterior.xy, 'r-', linewidth=2, label='Occupied Area')
        elif isinstance(unioned_OC, MultiPolygon):
            first = True
            for poly in unioned_OC.geoms:
                if first:
                    plt.plot(*poly.exterior.xy, 'r-', linewidth=2, label='Occupied Area')
                    first = False
                else:
                    plt.plot(*poly.exterior.xy, 'r-', linewidth=2)
        
        plotted_labels = {'Citroën Ami': False, 'VW Crafter': False, 'Standard Vehicle': False}
        for i in range(num_rects):
            rect_width, rect_height = vehicle_dims[i]
            angle_vehicle = best_params[2*num_rects + i]
            pos = best_params[2*i:2*i+2]
            rect = rotate_and_place_rectangle(rect_width, rect_height, angle_vehicle, pos)
            x_rect, y_rect = rect.exterior.xy

            if i == 0:
                label = 'Citroën Ami' if not plotted_labels['Citroën Ami'] else None
                plotted_labels['Citroën Ami'] = True
                plt.fill(x_rect, y_rect, color="#D55E00", label=label)
            elif i == 1:
                style = {'color': "#0072B2", 'linestyle': '-.', 'linewidth': 2}
                label = 'VW Crafter' if not plotted_labels['VW Crafter'] else None
                plotted_labels['VW Crafter'] = True
                plt.plot(x_rect, y_rect, label=label, **style)
            else:
                style = {'color': "#009E73", 'linestyle': '-', 'linewidth': 2}
                label = 'Standard Vehicle' if not plotted_labels['Standard Vehicle'] else None
                plotted_labels['Standard Vehicle'] = True
                plt.plot(x_rect, y_rect, label=label, **style)
        
        plt.xlabel("Relative X (m)", fontsize=14)
        plt.ylabel("Relative Y (m)", fontsize=14)
        plt.title("Optimal Vehicle Placement (Relative Coordinates)", fontsize=16)
        plt.legend(loc='lower right', fontsize=12)
        plt.gca().add_artist(ScaleBar(1, "m", length_fraction=0.1))
        plt.axis('equal')
        plt.grid(True)
        output_fig_relative_rep = f"optimal_placement_relative_hho_rep{rep}.png"
        plt.savefig(output_fig_relative_rep, dpi=300)
        plt.show()
        
        # --------------------------- 
        # Visualization: Original Coordinates
        # --------------------------- 
        R_inv = np.linalg.inv(R)
        Parea_orig_coords = np.dot(R_inv, np.array(Parea.exterior.coords).T).T + np.array([meanX, meanY])
        Parea_orig = Polygon(Parea_orig_coords)
        OCarea_orig = [Polygon(np.dot(R_inv, np.array(poly.exterior.coords).T).T + np.array([meanX, meanY])) 
                       for poly in OCarea]
        
        plt.figure(figsize=(10, 8))
        x_parking_orig, y_parking_orig = Parea_orig.exterior.xy
        plt.plot(x_parking_orig, y_parking_orig, 'k-', linewidth=2, label='Parking Area')
        
        unioned_OC_orig = unary_union(OCarea_orig)
        if isinstance(unioned_OC_orig, Polygon):
            plt.plot(*unioned_OC_orig.exterior.xy, 'r-', linewidth=2, label='Occupied Area')
        elif isinstance(unioned_OC_orig, MultiPolygon):
            first = True
            for poly in unioned_OC_orig.geoms:
                if first:
                    plt.plot(*poly.exterior.xy, 'r-', linewidth=2, label='Occupied Area')
                    first = False
                else:
                    plt.plot(*poly.exterior.xy, 'r-', linewidth=2)
        
        plotted_labels = {'Citroën Ami': False, 'VW Crafter': False, 'Standard Vehicle': False}
        for i in range(num_rects):
            rect_width, rect_height = vehicle_dims[i]
            angle_vehicle = best_params[2*num_rects + i]
            pos = best_params[2*i:2*i+2]
            rect = rotate_and_place_rectangle(rect_width, rect_height, angle_vehicle, pos)
            rect_coords_orig = np.dot(R_inv, np.array(rect.exterior.coords).T).T + np.array([meanX, meanY])
            rect_orig = Polygon(rect_coords_orig)
            x_rect_orig, y_rect_orig = rect_orig.exterior.xy
            
            if i == 0:
                label = 'Citroën Ami' if not plotted_labels['Citroën Ami'] else None
                plotted_labels['Citroën Ami'] = True
                plt.fill(x_rect_orig, y_rect_orig, color="#D55E00", label=label)
            elif i == 1:
                style = {'color': "#0072B2", 'linestyle': '-.', 'linewidth': 2}
                label = 'VW Crafter' if not plotted_labels['VW Crafter'] else None
                plotted_labels['VW Crafter'] = True
                plt.plot(x_rect_orig, y_rect_orig, label=label, **style)
            else:
                style = {'color': "#009E73", 'linestyle': '-', 'linewidth': 2}
                label = 'Standard Vehicle' if not plotted_labels['Standard Vehicle'] else None
                plotted_labels['Standard Vehicle'] = True
                plt.plot(x_rect_orig, y_rect_orig, label=label, **style)
        
        plt.xlabel("X (m)", fontsize=14)
        plt.ylabel("Y (m)", fontsize=14)
        plt.title("Optimal Vehicle Placement (Original Coordinates)", fontsize=16)
        plt.legend(loc='lower right', fontsize=12)
        plt.gca().add_artist(ScaleBar(1, "m", length_fraction=0.1))
        plt.axis('equal')
        plt.grid(True)
        output_fig_original_rep = f"optimal_placement_original_hho_rep{rep}.png"
        plt.savefig(output_fig_original_rep, dpi=300)
        plt.show()
        
        # --------------------------- 
        # Iteration vs Best Cost Progression Plot
        # --------------------------- 
        if rep_best_solution['history'] is not None:
            iterations, costs = zip(*rep_best_solution['history'])
            plt.figure(figsize=(8, 6))
            plt.plot(iterations, costs, 'b-', linewidth=2)
            plt.xlabel("Iteration", fontsize=14)
            plt.ylabel("Best Cost", fontsize=14)
            plt.title("Iteration vs Best Cost Progression (Best Trial)", fontsize=16)
            plt.grid(True)
            output_fig_progress_rep = f"progression_hho_rep{rep}.png"
            plt.savefig(output_fig_progress_rep, dpi=300)
            plt.show()
        
        # --------------------------- 
        # Save Shapefiles (Relative Coordinates)
        # --------------------------- 
        output_shapefile_relative_rep = f"optimal_parking_relative_hho_rep{rep}.shp"
        with shapefile.Writer(output_shapefile_relative_rep) as w_rel:
            w_rel.field('id', 'N')
            for i in range(num_rects):
                rect_width, rect_height = vehicle_dims[i]
                rect = rotate_and_place_rectangle(rect_width, rect_height,
                                                  best_params[2*num_rects + i],
                                                  best_params[2*i:2*i+2])
                w_rel.poly([list(rect.exterior.coords)])
                w_rel.record(i)
        prjString = (
            'PROJCS["WGS 84 / Pseudo-Mercator",GEOGCS["WGS 84",'
            'DATUM["WGS_1984",SPHEROID["WGS 84",6378137,298.257223563,'
            'AUTHORITY["EPSG","7030"]],AUTHORITY["EPSG","6326"]],'
            'PRIMEM["Greenwich",0,AUTHORITY["EPSG","8901"]],'
            'UNIT["degree",0.0174532925199433,AUTHORITY["EPSG","9122"]],'
            'AUTHORITY["EPSG","4326"]],UNIT["metre",1,AUTHORITY["EPSG","9001"]],'
            'PROJECTION["Mercator_1SP"],PARAMETER["central_meridian",0],'
            'PARAMETER["scale_factor",1],PARAMETER["false_easting",0],'
            'PARAMETER["false_northing",0],AXIS["X",EAST],AXIS["Y",NORTH],'
            'AUTHORITY["EPSG","3857"]]'
        )
        with open(output_shapefile_relative_rep.replace('.shp', '.prj'), 'w') as prj_file:
            prj_file.write(prjString)
        
        # --------------------------- 
        # Save Shapefiles (Original Coordinates)
        # --------------------------- 
        output_shapefile_original_rep = f"optimal_parking_original_hho_rep{rep}.shp"
        with shapefile.Writer(output_shapefile_original_rep) as w_orig:
            w_orig.field('id', 'N')
            for i in range(num_rects):
                rect_width, rect_height = vehicle_dims[i]
                rect = rotate_and_place_rectangle(rect_width, rect_height,
                                                  best_params[2*num_rects + i],
                                                  best_params[2*i:2*i+2])
                rect_coords_orig = np.dot(R_inv, np.array(rect.exterior.coords).T).T + np.array([meanX, meanY])
                rect_orig = Polygon(rect_coords_orig)
                w_orig.poly([list(rect_orig.exterior.coords)])
                w_orig.record(i)
        with open(output_shapefile_original_rep.replace('.shp', '.prj'), 'w') as prj_file:
            prj_file.write(prjString)
        
        print(f"Repetition {rep}: Visualizations and shapefiles saved.")
    else:
        # If no feasible solution is found for the repetition
        rep_summary.append({
            'Repetition': rep,
            'Max_Feasible_Vehicle_Count': None,
            'Cost': None,
            'Elapsed_Time_s': None
        })

# Save trial results and summary to Excel
df_trials = pd.DataFrame(trial_results)
df_summary = pd.DataFrame(rep_summary)
with pd.ExcelWriter(output_excel) as writer:
    df_trials.to_excel(writer, sheet_name='Trial Results', index=False)
    df_summary.to_excel(writer, sheet_name='Summary', index=False)
print(f"\nOptimization results saved to '{output_excel}'.")

script_end_time = time.time()
print(f"\nTotal elapsed time: {script_end_time - script_start_time:.2f} seconds")