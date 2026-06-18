# KPI analysis for simulator scaling
import numpy as np
import time

# Hadamard gate
H_gate = (1.0 / np.sqrt(2)) * np.array([[1.0,  1.0],
                                        [1.0, -1.0]], dtype=complex)

print(f"{'Qubits':<10}{'State Size':<15}{'Memory(Bytes)':<20}{'Execution Time(s)':<20}")
print("-" * 70)

# Test simulator performance for increasing numbers of qubits
for n in range(2, 11):

    state_size = 2**n

    # Initialize system in |0...0>
    state = np.zeros(state_size, dtype=complex)
    state[0] = 1.0

    # Expand H gate to act on an n-qubit system
    I = np.eye(2, dtype=complex)
    H_expanded = H_gate

    for i in range(n - 1):
        H_expanded = np.kron(H_expanded, I)

    # Measure gate execution time
    start_time = time.perf_counter()
    final_state = np.dot(H_expanded, state)
    end_time = time.perf_counter()

    execution_time = end_time - start_time

    # Memory usage of the state vector
    memory_usage = state.nbytes

    print(
        f"{n:<10}"
        f"{state_size:<15}"
        f"{memory_usage:<20}"
        f"{execution_time:<20.6f}"
    )