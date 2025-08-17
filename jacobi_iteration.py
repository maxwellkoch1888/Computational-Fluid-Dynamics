import numpy as np
import matplotlib.pyplot as plt

# To change number of unknowns, change the first argument passed into jacobi
# i.e. jacobi(4, 100, 500, 100, 0.5), jacobi(9, 100, 500, 100, 0.5), jacobi(99, 100, 500, 100, 0.5)

# Initialize rod temperature guess.
Ti_guess = 300

# Function requires number of unknown values, known rod start and end temp, k value, and length.
def jacobi(unknowns, Ti_start, Ti_end, k, length):
    # Calculate delta x, ae, and aw
    delta_x = length / (unknowns + 1)
    ae = k / delta_x
    aw = k / delta_x

    # Determine the b vector
    b = np.zeros(unknowns)
    b[0] = aw * Ti_start
    b[unknowns - 1] = ae * Ti_end

    # Build the Ti vector with initial guess value
    T_i = np.full(unknowns, Ti_guess)

    # Build the diagonally dominant A matrix
    A_matrix = np.zeros((unknowns, unknowns))
    for i in range(unknowns):
        A_matrix[i, i] = ae + aw
        if i < unknowns - 1:
            A_matrix[i, i + 1] = -aw
        if i > 0:
            A_matrix[i, i - 1] = -ae
          
    # Build the iteration matrix T
    T = np.zeros((unknowns, unknowns))
    for i in range(unknowns):
        for j in range(unknowns):
            if i == j:
                T[i, j] = 0
            else:
                T[i, j] = -A_matrix[i, j]/A_matrix[i, i]
    
    # Build the constant vector
    c = np.zeros(unknowns)
    for i in range(unknowns):
        c[i] = b[i]/A_matrix[i, i]

    # Calculate the analytical solution
    analytical = np.zeros(unknowns)
    for i in range(unknowns):
        analytical[i] = 100 + 800 * delta_x * (i + 1)

    # Set initial values for max_error, iteration, and plotting data sets
    original_error = np.divide((T_i - analytical), analytical)
    max_error = max(np.abs(original_error))
    iteration = 1
    iteration_plot = [0]
    Ti_plot = np.zeros((1, unknowns))
    Ti_plot[0, :] = T_i
    max_error_plot = [max(np.abs(original_error))]
    
    # Start jacobi iteration
    while max_error > 0.001:
        T_i_new = np.matmul(T, T_i) + c
        T_i = T_i_new

        # Calculate the max iteration error
        error = np.divide((T_i - analytical), analytical)
        max_error = max(np.abs(error))
        
        # Record the new Temperature value to plot later
        Ti_plot = np.vstack((Ti_plot, T_i))
        
        # Record the maximum error value to plot later
        max_error_plot.append(max_error)    

        # Record the iterations to plot later
        iteration += 1
        iteration_plot.append(iteration)
    
    # Plot the solution convergence of each unknown point
    for j in range(Ti_plot.shape[1]):
        plt.plot(iteration_plot, Ti_plot[:, j], label=f"T{j + 1}")
    plt.xlabel("Iteration Step")
    plt.ylabel("Temperature (°C)")
    plt.title("Iteration History")

    # Format the legend so that all T values in the legend are visible with the chart
    if unknowns < 30:
        
        plt.legend(loc="upper left", bbox_to_anchor=(1.02, 1), fontsize=8, frameon=True)
    
    plt.tight_layout()
    plt.show()

    # Plot the solution convergence in terms of max error
    plt.plot(iteration_plot, max_error_plot)
    plt.xlabel("Iteration Step")
    plt.ylabel("Iteration Error")
    plt.title("Maximum Iteration Error History")
    plt.show()

    print("Estimated temperature at each point")
    print(T_i)
    print()
    print("Analytical temperaure at each point")
    print(analytical)
    print()
    print("Number of iterations")
    print(iteration)
    print()
    print("Maximum error")
    print(max_error)


jacobi(4, 100, 500, 100, 0.5)
