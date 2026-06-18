# Simulation of a basic quantum computer
import numpy as np
import matplotlib.pyplot as plt

# Define single-qubit basis states
state_0 = np.array([1.0, 0.0], dtype=complex)
state_1 = np.array([0.0, 1.0], dtype=complex)

# Define quantum gates
X_gate = np.array([[0.0, 1.0],
                   [1.0, 0.0]], dtype=complex)

H_gate = (1.0 / np.sqrt(2)) * np.array([[1.0,  1.0],
                                        [1.0, -1.0]], dtype=complex)

# Create superposition from |0>
new_state = np.dot(H_gate, state_0)

print("New State Vector:")
print(new_state)

# Calculate measurement probabilities
prob_0 = np.abs(new_state[0])**2
prob_1 = np.abs(new_state[1])**2

print(f"\nProbability of being 0: {prob_0 * 100}%")
print(f"Probability of being 1: {prob_1 * 100}%")

# Two-qubit CNOT gate
CNOT_gate = np.array([
    [1.0, 0.0, 0.0, 0.0],
    [0.0, 1.0, 0.0, 0.0],
    [0.0, 0.0, 0.0, 1.0],
    [0.0, 0.0, 1.0, 0.0]
], dtype=complex)

# Simulate quantum measurement
def measure(state):
    probabilities = np.abs(state)**2
    result = np.random.choice(len(state), p=probabilities)
    return result

# Initialize system in |00>
state_00 = np.array([1.0, 0.0, 0.0, 0.0], dtype=complex)

# Expand H so it acts on the first qubit of a two-qubit system
I = np.eye(2, dtype=complex)
H_expanded = np.kron(H_gate, I)

# Generate Bell state
step1_state = np.dot(H_expanded, state_00)
final_state = np.dot(CNOT_gate, step1_state)

print("Final State Vector:")
print(final_state)

# Calculate Bell-state probabilities
prob_00 = np.abs(final_state[0])**2
prob_01 = np.abs(final_state[1])**2
prob_10 = np.abs(final_state[2])**2
prob_11 = np.abs(final_state[3])**2

print(f"\nProbability of 00: {prob_00 * 100}%")
print(f"Probability of 01: {prob_01 * 100}%")
print(f"Probability of 10: {prob_10 * 100}%")
print(f"Probability of 11: {prob_11 * 100}%")

measurement = measure(final_state)

print("\nRandom Measurement Result:")
print(format(measurement, '02b'))

# Verify probability normalization
total_probability = np.sum(np.abs(final_state)**2)

print(f"\nTotal Probability = {total_probability}")

# Probability visualization
states = ['00', '01', '10', '11']
probabilities = [prob_00, prob_01, prob_10, prob_11]

plt.bar(states, probabilities)

plt.title("Bell State Measurement Probabilities")
plt.xlabel("Quantum State")
plt.ylabel("Probability")

plt.show()