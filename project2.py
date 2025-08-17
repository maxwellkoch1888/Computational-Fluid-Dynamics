import numpy as np
import matplotlib.pyplot as plt

# Build and print the analytical solution (equal to the initial condition)
# Define the values of delta x, CFL number, and delta t
delta_x = 10 / 160
gamma = 0.25
delta_t = gamma * delta_x

# Initialize x, phi_xvalues, and phi_previous
x=0
phi_xvalues = np.zeros(160)
phi_previous = np.zeros(160)
# Calculate the values for all interval steps
for i in range(160):
    # Set phi_xvalues equal to x to plot later
    phi_xvalues[i] = x
    # Calculate the value of phi using the initial condition provided in the project 3 description.
    if 0 <= x <= 2 * np.pi:
        phi_previous[i] = 1 - np.cos(x)
    else:
        phi_previous[i] = 0
    # march x forward
    x += delta_x

# plot the initial condition
plt.plot(phi_xvalues, phi_previous)
plt.xlabel("x-location (meters)")
plt.ylabel("phi (meters)")
plt.show()

# Build the function used to plot the first-order upwind method
def first_order_upwind(intervals):
    # Use the CFL number to calculate values of delta x and delta t
    delta_x = 10/intervals
    gamma = 0.25
    delta_t = gamma*delta_x

    # Initialize t, x, and the phi values. 
    t = 0
    x = 0
    phi_xvalues = np.zeros(intervals)
    # phi previous and phi current are used to update values 
    phi_previous = np.zeros(intervals)
    phi_current = np.zeros(intervals)

    # Build the initial condition using the same process as the analytical solution
    for i in range(intervals):
        # Set phi_xvalues equal to x to plot later
        phi_xvalues[i] = x
        # Calculate the value of phi using the initial condition provided in the project 3 description.
        if 0 <= x <= 2 * np.pi:
            phi_previous[i] = 1 - np.cos(x)
        else:
            phi_previous[i] = 0
        # march x forward
        x += delta_x

    # Implement the scheme
    while t <= 20:
        # Boundary condition for scheme
        phi_current[0] = phi_previous[0] - gamma * (phi_previous[0] - phi_previous[-1])
        # Points that don't include the boundary condition
        for i in range(1, intervals):
            phi_current[i] = phi_previous[i] - gamma*(phi_previous[i] - phi_previous[i-1])
        
        # Store values to plot later
        if t in [1,5,20]:
            plt.plot(phi_xvalues, phi_current, label=f"{t} seconds")
        # Update phi values and march time forward
        phi_previous[:] = phi_current
        t += delta_t
    
    # Plot the scheme
    plt.xlabel("x-location (meters)")
    plt.ylabel("phi (meters)")
    plt.legend()
    plt.show()
    
# Call all three interval cases
first_order_upwind(40)
first_order_upwind(80)
first_order_upwind(160)

# Build the function for the second order upwind method
def second_order_CD(intervals):
    # Use the CFL number to calculate values of delta x and delta t
    delta_x = 10/intervals
    gamma = 0.25
    delta_t = gamma*delta_x

    # Initialize t, x, and the phi values. 
    t = 0
    x = 0
    phi_xvalues = np.zeros(intervals)
    # phi previous and phi current are used to update values 
    phi_previous = np.zeros(intervals)
    phi_current = np.zeros(intervals)

    # Build the initial condition using the same process as the analytical solution
    for i in range(intervals):
        # Set phi_xvalues equal to x to plot later
        phi_xvalues[i] = x
        # Calculate the value of phi using the initial condition provided in the project 3 description.
        if 0 <= x <= 2 * np.pi:
            phi_previous[i] = 1 - np.cos(x)
        else:
            phi_previous[i] = 0
        # march x forward
        x += delta_x
    
    # Implement the scheme
    while t <= 20:
        # Boundary conditions for the scheme
        phi_current[0] = phi_previous[0] - gamma/2 * (phi_previous[1] - phi_previous[intervals-1])
        phi_current[intervals-1] = phi_previous[intervals-1] - gamma/2 * (phi_previous[0] - phi_previous[intervals-2])
        # Calculate all points outside of the boundary condition
        for i in range(1,intervals-1):
            phi_current[i] = phi_previous[i] - gamma/2*(phi_previous[i+1] - phi_previous[i-1])
        
        # Store values to plot later
        if t in [1, 5, 20]:
            plt.plot(phi_xvalues, phi_current, label=f"{t} seconds")
        
        # Update phi values and march time forward
        phi_previous[:] = phi_current
        t += delta_t
        
    # Plot values 
    plt.xlabel("x-location (meters)")
    plt.ylabel("phi (meters)")
    plt.legend()
    plt.show()
        
#  Call all three interval sizes
second_order_CD(40)
second_order_CD(80)
second_order_CD(160)

# Build the scheme for the beam-warming method
def beam_warming(intervals):
    # Use the CFL number to calculate values of delta x and delta t
    delta_x = 10/intervals
    gamma = 0.25
    delta_t = gamma*delta_x

    # Initialize t, x, and the phi values. 
    t = 0
    x = 0
    phi_xvalues = np.zeros(intervals)
    # phi previous and phi current are used to update values 
    phi_previous = np.zeros(intervals)
    phi_current = np.zeros(intervals)

    # Build the initial condition using the same process as the analytical solution
    for i in range(intervals):
        # Set phi_xvalues equal to x to plot later
        phi_xvalues[i] = x
        # Calculate the value of phi using the initial condition provided in the project 3 description.
        if 0 <= x <= 2 * np.pi:
            phi_previous[i] = 1 - np.cos(x)
        else:
            phi_previous[i] = 0
        # march x forward
        x += delta_x

    # Implement the scheme
    while t <= 20:
        # Calculate the boundary conditions
        phi_current[0] = phi_previous[0] - gamma/2 * \
                                     (3*phi_previous[0] - 4*phi_previous[intervals-1] + phi_previous[intervals-2]) \
                                     + (gamma**2)/2 * (phi_previous[0] - 2*phi_previous[intervals-1] + phi_previous[intervals-2])
        phi_current[1] = phi_previous[1] - gamma/2 * \
                                     (3*phi_previous[1] - 4*phi_previous[0] + phi_previous[intervals-1]) \
                                     + (gamma**2)/2 * (phi_previous[1] - 2*phi_previous[0] + phi_previous[intervals-1])
        # Calculate all points outside of the boundary conditions
        for i in range(2, intervals):
            phi_current[i] = phi_previous[i] - gamma/2 * \
                                     (3*phi_previous[i] - 4*phi_previous[i-1] + phi_previous[i-2]) \
                                     + (gamma**2)/2 * (phi_previous[i] - 2*phi_previous[i-1] + phi_previous[i-2])

        # Save values to plot later
        if t in [1, 5, 20]:
            plt.plot(phi_xvalues, phi_current, label=f"{t} seconds")

        # Update values of phi and march time forward
        phi_previous = phi_current
        t += delta_t
        
    # Plot values
    plt.xlabel("x-location (meters)")
    plt.ylabel("phi (meters)")
    plt.legend()
    plt.show()

# Call all three interval sizes
beam_warming(40)
beam_warming(80)
beam_warming(160)
