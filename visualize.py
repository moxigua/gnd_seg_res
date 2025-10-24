import open3d as o3d
import numpy as np
import argparse
import os

def visualize_point_cloud(file_path):
    """
    Reads a header-less CSV file containing point cloud data using NumPy
    and visualizes it with Open3D. Points are colored based on their label.

    Args:
        file_path (str): The path to the CSV file.
    """
    if not os.path.exists(file_path):
        print(f"Error: The file '{file_path}' was not found.")
        return

    try:
        # Read the header-less CSV file using NumPy
        print(f"Loading data from: {file_path}")
        data = np.loadtxt(file_path, delimiter=',')

        # Ensure data has 4 columns
        if data.shape[1] != 4:
            print(f"Error: Expected 4 columns (x, y, z, label), but found {data.shape[1]}.")
            return

        # Separate xyz coordinates and labels
        points = data[:, :3]  # First three columns are xyz
        labels = data[:, 3]   # Fourth column is the label

        # Create an Open3D PointCloud object
        pcd = o3d.geometry.PointCloud()
        pcd.points = o3d.utility.Vector3dVector(points)

        # Assign colors based on the label
        # Ground points (label=1) will be green, non-ground (label=0) will be red
        colors = np.zeros((len(points), 3))
        labels = labels.astype(int)
        
        ground_mask = (labels == 1)
        nonground_mask = (labels == 0)

        colors[ground_mask] = [0, 0.8, 0]    # Green for ground
        colors[nonground_mask] = [1, 0, 0]  # Red for non-ground
        
        # Handle any other labels by coloring them blue
        other_mask = ~np.logical_or(ground_mask, nonground_mask)
        if np.any(other_mask):
            colors[other_mask] = [0, 0, 1] # Blue for any other labels
            print(f"Found labels other than 0 and 1; colored them blue.")
            
        pcd.colors = o3d.utility.Vector3dVector(colors)

        # Visualize the point cloud
        print("Displaying point cloud. Press 'q' in the window to close.")
        o3d.visualization.draw_geometries([pcd], window_name=f"Visualization of {file_path}")

    except Exception as e:
        print(f"An error occurred while processing the file: {e}")

if __name__ == "__main__":
    # Set up argument parser
    parser = argparse.ArgumentParser(description="Visualize a 3D point cloud from a header-less CSV file.")
    parser.add_argument("-p", "--path", type=str, required=True, help="Path to the input CSV file.")
    
    # Parse the arguments
    args = parser.parse_args()
    
    # Call the visualization function with the provided file path
    visualize_point_cloud(args.path)