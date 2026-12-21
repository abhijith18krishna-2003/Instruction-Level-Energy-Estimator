# INSTRUCTION-LEVEL POWER AND ENERGY ESTIMATOR

print("=" * 55)
print("       INSTRUCTION-LEVEL POWER AND ENERGY ESTIMATOR")
print("=" * 55)

# Energy cost table (relative energy units)

energy_cost = {
    "Arithmetic": 2,
    "Logical": 1,
    "Memory": 5,
    "Branch": 3
}

instruction_count = {}

print("\nENERGY COST TABLE")
print("-" * 40)

for instruction, cost in energy_cost.items():
    print(f"{instruction}: {cost} units")

# Get instruction workload

print("\nENTER INSTRUCTION COUNTS")
print("-" * 40)

for instruction in energy_cost:

    while True:
        try:
            count = int(input(f"Enter number of {instruction} instructions: "))

            if count < 0:
                print("Please enter a non-negative number.")
                continue

            instruction_count[instruction] = count
            break

        except ValueError:
            print("Invalid input! Enter a whole number.")

# Calculate energy consumption

total_energy = 0

energy_breakdown = {}

for instruction in energy_cost:

    energy = (
        instruction_count[instruction]
        * energy_cost[instruction]
    )

    energy_breakdown[instruction] = energy

    total_energy += energy

# Display results

print("\n" + "=" * 55)
print("             ENERGY BREAKDOWN REPORT")
print("=" * 55)

print(f"{'Instruction':<15}{'Count':<10}{'Energy':<10}")

for instruction in energy_cost:

    print(
        f"{instruction:<15}"
        f"{instruction_count[instruction]:<10}"
        f"{energy_breakdown[instruction]:<10}"
    )

print("-" * 55)

print("TOTAL INSTRUCTIONS:",
      sum(instruction_count.values()))

print("TOTAL ENERGY:",
      total_energy, "units")

# Find highest energy-consuming instruction

if total_energy > 0:

    highest = max(energy_breakdown, key=energy_breakdown.get)

    print("\nHIGHEST ENERGY CONSUMING CATEGORY:", highest)

    print("\nENERGY PERCENTAGE")

    for instruction, energy in energy_breakdown.items():

        percentage = (energy / total_energy) * 100

        print(f"{instruction}: {percentage:.2f}%")

else:
    print("\nNo energy consumption recorded.")

print("\nSIMULATION COMPLETED SUCCESSFULLY!")
print("=" * 55)
print("=" * 55)
# GRAPHICAL ENERGY ANALYSIS

import matplotlib.pyplot as plt

# Prepare graph data

instructions = list(energy_breakdown.keys())
energy_values = list(energy_breakdown.values())

# BAR CHART

plt.figure(figsize=(8, 5))

plt.bar(instructions, energy_values)

plt.title("Energy Consumption by Instruction Type")
plt.xlabel("Instruction Type")
plt.ylabel("Energy Consumption (Units)")

plt.grid(axis="y")

plt.show()

# PIE CHART

if total_energy > 0:

    plt.figure(figsize=(7, 7))

    plt.pie(
        energy_values,
        labels=instructions,
        autopct="%1.2f%%",
        startangle=90
    )

    plt.title("Energy Consumption Percentage")

    plt.show(block=True)

print("Graphical analysis completed successfully!")
# PIE CHART

if total_energy > 0:

    plt.figure(figsize=(7, 7))

    plt.pie(
        energy_values,
        labels=instructions,
        autopct="%1.2f%%",
        startangle=90
    )

    plt.title("Energy Consumption Percentage")

    plt.show(block=True)

print("Graphical analysis completed successfully!")
# MULTIPLE WORKLOAD SIMULATION

print("\n")
print("=" * 55)
print("       MULTIPLE WORKLOAD ENERGY COMPARISON")
print("=" * 55)

workloads = {
    "Low": {
        "Arithmetic": 20,
        "Logical": 30,
        "Memory": 10,
        "Branch": 5
    },

    "Medium": {
        "Arithmetic": 100,
        "Logical": 150,
        "Memory": 50,
        "Branch": 30
    },

    "High": {
        "Arithmetic": 300,
        "Logical": 400,
        "Memory": 200,
        "Branch": 100
    }
}

workload_results = {}

for workload, counts in workloads.items():

    total = 0

    for instruction, count in counts.items():

        total += count * energy_cost[instruction]

    workload_results[workload] = total

    print(f"{workload} Workload Energy: {total} units")


# WORKLOAD COMPARISON GRAPH

plt.figure(figsize=(8, 5))

plt.bar(
    workload_results.keys(),
    workload_results.values()
)

plt.title("Energy Consumption Across Different Workloads")
plt.xlabel("Workload Type")
plt.ylabel("Energy Consumption (Units)")

plt.grid(axis="y")

plt.show()

print("\nMultiple workload simulation completed!")
