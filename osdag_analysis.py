# osdag_analysis.py - CORRECTED VERSION
import xarray as xr
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D
import pandas as pd
import os

print("Osdag Screening Task - Starting Analysis...")

# First, let's check what files we have in the directory
print("Files in current directory:")
for file in os.listdir('.'):
    print(f" - {file}")

# Load the Xarray dataset
try:
    dataset_files = [f for f in os.listdir('.') if f.endswith('.nc') or 'xarray' in f.lower()]
    print(f"Found dataset files: {dataset_files}")
    
    if dataset_files:
        ds = xr.open_dataset(dataset_files[0])
        print("Dataset loaded successfully!")
        print(f"Dataset variables: {list(ds.data_vars)}")
        print(f"Dataset dimensions: {dict(ds.dims)}")
    else:
        print("No dataset file found! Please check if the file is downloaded.")
        exit()
        
except Exception as e:
    print(f"Error loading dataset: {e}")
    exit()

# Explore the dataset structure
print("\n=== Dataset Exploration ===")
print(ds)

# Check what's inside
print("\n=== Available Components ===")
components = ds.Component.values
print(f"Total components: {len(components)}")

# Find Mz and Vy components
mz_components = [comp for comp in components if 'Mz' in comp]
vy_components = [comp for comp in components if 'Vy' in comp]
print(f"Mz components: {mz_components}")
print(f"Vy components: {vy_components}")

# TASK 1: Central Girder SFD & BMD
print("\n" + "="*50)
print("TASK 1: Central Girder SFD & BMD")
print("="*50)

# Define central girder elements FIRST
central_girder_elements = [15, 24, 33, 42, 51, 60, 69, 78, 83]
print(f"Central girder elements: {central_girder_elements}")

def extract_girder_data_improved(element_list):
    """Extract Mz and Vy data with proper positioning"""
    mz_positions = []
    mz_values = []
    vy_positions = [] 
    vy_values = []
    
    current_position = 0
    
    for i, element_id in enumerate(element_list):
        element_data = ds.forces.sel(Element=element_id)
        
        # Get Mz and Vy values
        mz_i = element_data.sel(Component='Mz_i').values
        mz_j = element_data.sel(Component='Mz_j').values
        vy_i = element_data.sel(Component='Vy_i').values
        vy_j = element_data.sel(Component='Vy_j').values
        
        # For BMD: plot moments at element positions
        mz_positions.extend([current_position, current_position + 1])
        mz_values.extend([mz_i, mz_j])
        
        # For SFD: shear force is constant within each element
        vy_positions.extend([current_position, current_position + 1])
        vy_values.extend([vy_i, vy_i])  # Constant shear in element
        
        current_position += 1
    
    return (np.array(mz_positions), np.array(mz_values), 
            np.array(vy_positions), np.array(vy_values))

# Extract improved data
mz_pos, mz_vals, vy_pos, vy_vals = extract_girder_data_improved(central_girder_elements)

print(f"Number of points: {len(mz_pos)}")
print(f"Mz range: {min(mz_vals):.2f} to {max(mz_vals):.2f}")
print(f"Vy range: {min(vy_vals):.2f} to {max(vy_vals):.2f}")

# Create professional-looking plots
plt.figure(figsize=(14, 10))

# Bending Moment Diagram (BMD)
plt.subplot(2, 1, 1)
plt.plot(mz_pos, mz_vals, 'b-', linewidth=2.5, label='Bending Moment (Mz)')
plt.fill_between(mz_pos, mz_vals, alpha=0.2, color='blue')
plt.ylabel('Bending Moment (kN·m)', fontsize=12, fontweight='bold')
plt.title('BENDING MOMENT DIAGRAM (BMD) - CENTRAL LONGITUDINAL GIRDER', 
          fontsize=14, fontweight='bold', pad=20)
plt.grid(True, alpha=0.3, linestyle='--')
plt.legend(fontsize=11)
plt.axhline(y=0, color='k', linestyle='-', alpha=0.8, linewidth=0.8)

# Add element labels
for i, elem in enumerate(central_girder_elements):
    plt.text(i + 0.5, max(mz_vals)*0.8, f'E{elem}', 
             ha='center', va='center', fontweight='bold',
             bbox=dict(boxstyle="round,pad=0.3", facecolor='lightblue', alpha=0.7))

# Shear Force Diagram (SFD)
plt.subplot(2, 1, 2)
plt.plot(vy_pos, vy_vals, 'r-', linewidth=2.5, label='Shear Force (Vy)', drawstyle='steps-post')
plt.fill_between(vy_pos, vy_vals, alpha=0.2, color='red', step='post')
plt.xlabel('Position Along Girder (Element Sequence)', fontsize=12, fontweight='bold')
plt.ylabel('Shear Force (kN)', fontsize=12, fontweight='bold')
plt.title('SHEAR FORCE DIAGRAM (SFD) - CENTRAL LONGITUDINAL GIRDER', 
          fontsize=14, fontweight='bold', pad=20)
plt.grid(True, alpha=0.3, linestyle='--')
plt.legend(fontsize=11)
plt.axhline(y=0, color='k', linestyle='-', alpha=0.8, linewidth=0.8)

# Add element labels
for i, elem in enumerate(central_girder_elements):
    plt.text(i + 0.5, max(vy_vals)*0.8, f'E{elem}', 
             ha='center', va='center', fontweight='bold',
             bbox=dict(boxstyle="round,pad=0.3", facecolor='lightcoral', alpha=0.7))

plt.tight_layout()
plt.savefig('task1_sfd_bmd_improved.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.show()

print("\n✓ Task 1 completed successfully!")
print("✓ Improved plots saved as 'task1_sfd_bmd_improved.png'")

# TASK 2: 3D SFD and BMD Visualization
print("\n" + "="*60)
print("TASK 2: 3D Shear Force and Bending Moment Diagrams")
print("="*60)

# Define all girder sequences
girder_sequences = {
    'Girder 1': [17, 26, 35, 44, 53, 62, 71, 80, 85],
    'Girder 2': [16, 27, 36, 45, 54, 63, 72, 79, 84], 
    'Girder 3': [15, 28, 37, 46, 55, 64, 73, 78, 83],
    'Girder 4': [14, 29, 38, 47, 56, 65, 74, 77, 82],
    'Girder 5': [13, 30, 39, 48, 57, 66, 75, 76, 81]
}

print("Girder sequences defined:")
for girder, elements in girder_sequences.items():
    print(f"  {girder}: {elements}")

def create_3d_visualization(force_type='Mz'):
    """Create 3D visualization for all girders"""
    
    fig = plt.figure(figsize=(16, 12))
    ax = fig.add_subplot(111, projection='3d')
    
    colors = ['red', 'blue', 'green', 'orange', 'purple']
    
    for idx, (girder_name, elements) in enumerate(girder_sequences.items()):
        print(f"Processing {girder_name}...")
        
        x_positions = []
        y_positions = [] 
        force_values = []
        
        for element_id in elements:
            element_data = ds.forces.sel(Element=element_id)
            
            # Get coordinates (using y as horizontal position for now)
            y_coord = idx * 2  # Space girders apart
            
            # Get force values
            if force_type == 'Mz':
                force_i = element_data.sel(Component='Mz_i').values
                force_j = element_data.sel(Component='Mz_j').values
            else:  # Vy
                force_i = element_data.sel(Component='Vy_i').values
                force_j = element_data.sel(Component='Vy_j').values
            
            # Create positions along girder
            for pos in range(2):  # i and j ends
                x_positions.append(pos)
                y_positions.append(y_coord)
                force_values.append(force_i if pos == 0 else force_j)
        
        # Create 3D bars
        x_pos = np.array(x_positions)
        y_pos = np.array(y_positions)
        forces = np.array(force_values)
        
        # Plot each girder as a line with force magnitude as height
        for i in range(len(elements)):
            start_idx = i * 2
            end_idx = start_idx + 2
            
            x_segment = x_pos[start_idx:end_idx]
            y_segment = y_pos[start_idx:end_idx] 
            force_segment = np.abs(forces[start_idx:end_idx])  # Use absolute values for height
            
            # Create 3D line
            ax.plot(x_segment, y_segment, force_segment, 
                   color=colors[idx], linewidth=3, label=girder_name if i == 0 else "")
    
    # Customize the plot
    force_label = 'Bending Moment (Mz)' if force_type == 'Mz' else 'Shear Force (Vy)'
    title = f'3D {force_label} Diagram - All Girders (MIDAS Style)'
    
    ax.set_xlabel('Longitudinal Position', fontweight='bold', fontsize=12)
    ax.set_ylabel('Girder Number', fontweight='bold', fontsize=12)
    ax.set_zlabel(force_label, fontweight='bold', fontsize=12)
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
    
    # Add legend
    ax.legend(loc='upper left', bbox_to_anchor=(0, 1))
    
    # Set viewing angle
    ax.view_init(elev=30, azim=45)
    
    plt.tight_layout()
    filename = f'task2_3d_{force_type.lower()}.png'
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"✓ 3D {force_label} plot saved as '{filename}'")

# Create 3D visualizations
print("\nCreating 3D Bending Moment Diagram...")
create_3d_visualization('Mz')

print("\nCreating 3D Shear Force Diagram...")
create_3d_visualization('Vy')

print("\n🎉 ALL TASKS COMPLETED SUCCESSFULLY! 🎉")
print("📁 Generated files:")
print("   - task1_sfd_bmd_improved.png (Task 1)")
print("   - task2_3d_mz.png (Task 2 - Bending Moment)")
print("   - task2_3d_vy.png (Task 2 - Shear Force)")