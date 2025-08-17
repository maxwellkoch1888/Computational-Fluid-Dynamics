import numpy as np
import matplotlib.pyplot as plt

# Build the 1-D problem 
def one_dimension(gamma):
    # Define initial values
    length = 10.25
    delta_x = 0.25
    delta_t = gamma * delta_x**2
    intervals = int(length / delta_x)
    max_time = 10
    steps = int(max_time / delta_t)

    # Initialize the bar
    current_temp = np.full(intervals, 100.0)
    current_temp[-1] = 200.0
    # Build a second vector for time marching
    new_temp = np.copy(current_temp)

    # Track temperature at x = 0 and x = 5.125 to plot later
    x0_plot = [current_temp[0]]
    x5125_index = int(5.25 / delta_x)
    x5125_plot = [current_temp[x5125_index]]
    t_plot = [0]

    # Build the time loop for the scheme
    for step in range(1, steps+1):
        # Define the boundary conditions
        new_temp[intervals-1] = 200
        current_temp[intervals-1] = 200
        new_temp[1] = new_temp[0]
        current_temp[1] = current_temp[0]
        
        # Implement the scheme
        for i in range(1, intervals - 1):
            new_temp[i] = current_temp[i] + gamma * (current_temp[i+1] - 2*current_temp[i] + current_temp[i - 1])
        # Update the current values
        current_temp[:] = new_temp[:]

        # Store the values at x=0 and x=5.125
        t_plot.append(step * delta_t)
        x0_plot.append(current_temp[0])
        x5125_plot.append(current_temp[x5125_index])

    # Create 2D contourplot
    # Add an arbitrary height to represent the bar
    height = 10  
    temp_2d = np.tile(current_temp, (height, 1))

    # Set the x and y locations
    x = np.linspace(0, length, intervals)
    y = np.linspace(0, 1, height)
    X, Y = np.meshgrid(x, y)

    # Build the contour plot
    plt.figure(figsize=(10, 4))
    contour = plt.contourf(X, Y, temp_2d, levels=50, cmap='hot')
    cbar = plt.colorbar(contour)
    cbar.set_label("Temperature (°C)")
    plt.xlabel("Position along the bar (m)")
    plt.ylabel("Bar Height (for visualization)")
    plt.tight_layout()
    plt.show()

    # Plot the temp over time at x=0 and x=5.125
    plt.figure(figsize=(10, 4))
    plt.plot(t_plot, x0_plot, label="x = 0", color='blue')
    plt.plot(t_plot, x5125_plot, label="x = 5.125", color='green')
    plt.xlabel("Time (s)")
    plt.ylabel("Temperature (°C)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# Call the two cases
case2 = 1/6
one_dimension(0.5)
one_dimension(case2)

# Build the 2-D problem function
def two_dimension(interval):
    # Define initial values
    intervals = interval + 1
    gamma = 0.25
    length = 1
    delta_x = length / intervals
    delta_t = gamma * delta_x ** 2
    max_time = 10
    steps = int(max_time / delta_t)

    # Initialize the  temperature matrix
    current_temp = np.full((intervals, intervals), 100.0)

    # Implement the initial boundary conditions
    current_temp[0, :] = 200
    current_temp[:, -1] = 200
    current_temp[:, 0] = 100 
    current_temp[-1, :] = 100   

    # Build a second matrix for time marching
    new_temp = np.copy(current_temp)

    # Track temperature at (0.4,0.4) and (0.8, 0.8)
    x4_index = int(0.4 / delta_x)
    x8_index = int(0.8 / delta_x)
    flipped_x4_index = intervals - x4_index-1
    flipped_x8_index = intervals - x8_index-1
    
    x4_plot = [current_temp[flipped_x4_index, x4_index]]
    x8_plot = [current_temp[flipped_x8_index, x8_index]]
    
    t_plot = [0]

    # Build the time loop
    for step in range(1, steps + 1):
        # Apply vectorized finite difference scheme to reduce computation time
        new_temp[1:-1, 1:-1] = current_temp[1:-1, 1:-1] + gamma * (
            current_temp[2:, 1:-1] + current_temp[:-2, 1:-1] +
            current_temp[1:-1, 2:] + current_temp[1:-1, :-2] -
            4 * current_temp[1:-1, 1:-1]
        )

        # Reapply the boundary conditions
        new_temp[0, :] = 200
        new_temp[:, -1] = 200
        new_temp[:, 0] = 100
        new_temp[-1, :] = 100

        current_temp[:] = new_temp[:]
        
        # Store the temp at (0.4, 0.4) and (0.8, 0.8)
        # if step % 100 == 0:
        current_time = step * delta_t
        x4_plot.append(current_temp[flipped_x4_index, x4_index])
        x8_plot.append(current_temp[flipped_x8_index, x8_index])
        t_plot.append(current_time)
    
        # Print the current time to show how far along the code is when running
        if np.isclose(current_time % 1, 0, atol=delta_t / 2) and 0 <= current_time <= 10:
            print(f"Time = {current_time:.2f} s")
    
    print("\nFinal Temperature Matrix:\n")
    np.set_printoptions(suppress=True, linewidth=200, precision=1)
    print(np.round(current_temp, 1))
    
    # print(x8_plot)
    # Build the contour plot of final temperature distribution
    x = np.linspace(0, length, intervals)
    y = np.linspace(0, length, intervals)
    X, Y = np.meshgrid(x, y)

    plt.figure(figsize=(8, 6))
    contour = plt.contourf(X, Y, np.flipud(current_temp), cmap='hot')  # Flip vertically
    cbar = plt.colorbar(contour)
    cbar.set_label("Temperature (°C)")
    plt.xlabel("X Position")
    plt.ylabel("Y Position")
    plt.tight_layout()
    plt.show()

    # Build the temperature at points over time plot
    plt.figure(figsize=(8, 4))
    plt.plot(t_plot, x4_plot, label="Temp at (0.4, 0.4)")
    plt.plot(t_plot, x8_plot, label="Temp at (0.8, 0.8)")
    plt.xlabel("Time (s)")
    plt.ylabel("Temperature (°C)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
    
# Call the three cases
two_dimension(5)
two_dimension(10)
two_dimension(100)

