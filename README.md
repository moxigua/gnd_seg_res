# Ground Segmentation Results for Roadside LiDAR

This repository contains the ground segmentation results from the paper "Ground Segmentation Method for Roadside LiDAR with Uncertain Installation Posture".

## Overview

The data is organized into directories corresponding to different test sites. Within each site directory, the segmentation results are stored in CSV files. The file naming convention is as follows:

`<tilt_angle>.csv`



For example, `0_30.csv` represents rx=0 ry=30.

## Data Format

Each CSV file contains raw point cloud data **without a header row**. The four columns correspond to:
1.  `x`: The x-coordinate of the point.
2.  `y`: The y-coordinate of the point.
3.  `z`: The z-coordinate of the point.
4.  `label`: The segmentation label for the point (e.g., 1 for ground, 0 for non-ground).

## Visualization

A Python script is provided to visualize the point cloud data using the Open3D library.

### Prerequisites

- Python 3.x
- Open3D
- NumPy

You can install the necessary libraries using pip:

```bash
pip install open3d numpy
```

### Usage

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   ```
2. **Navigate to the directory containing the script.**
3. **Run the visualization script using the `-p` argument to specify the file path:**
   ```bash
   python visualize.py -p path/to/your/file.csv
   ```
   **Example:**
   ```bash
   python visualize.py -p Site1/0_5.csv
   ```

