# Case Study 51: Bus Passenger Occupancy Simulation
# Syllabus topics: Tuples, Unpacking, Loops, Conditionals, Variables, Arithmetic Operators

MAX_CAPACITY = 50
onboard = 0
peak_passengers = 0
peak_stop = ""
violations = []

route_stops = [
    (1, "Central Terminal", 0, 24),
    (2, "Tech Park Gate", 5, 19),
    (3, "City Mall", 8, 25),       # 38 - 8 + 25 = 55 -> Violation (+5)
    (4, "University North", 20, 12), # 55 - 20 + 12 = 47 -> Normal
    (5, "Engineering Block", 10, 16),# 47 - 10 + 16 = 53 -> Violation (+3)
    (6, "Hostel Complex", 53, 0)     # 53 - 53 + 0 = 0 -> Empty at terminus
]

print("=" * 82)
print(f"CAMPUS BUS OCCUPANCY SIMULATION | MAX CAPACITY: {MAX_CAPACITY} PASSENGERS")
print("=" * 82)
print(f"{'Stop':<6}{'Stop Name':<20}{'Alighted':<10}{'Boarded':<10}{'Onboard':<10}{'Status'}")
print("-" * 82)

for stop in route_stops:
    stop_no, stop_name, alighted, boarded = stop

    if alighted > onboard:
        alighted = onboard

    onboard = onboard - alighted + boarded

    if onboard > peak_passengers:
        peak_passengers = onboard
        peak_stop = stop_name

    if onboard > MAX_CAPACITY:
        excess = onboard - MAX_CAPACITY
        status = f"VIOLATION (+{excess} over limit)"
        violations.append((stop_no, stop_name, onboard, excess))
    else:
        status = "OK"

    print(f"{stop_no:<6}{stop_name:<20}{alighted:<10}{boarded:<10}{onboard:<10}{status}")

print("=" * 82)
print(f"Peak Occupancy : {peak_passengers} passengers at '{peak_stop}'")
print(f"Total Overloaded Stops: {len(violations)}")
for v_no, v_name, v_load, v_exc in violations:
    print(f"  * Stop {v_no} ({v_name}): {v_load} onboard ({v_exc} above capacity)")
print("=" * 82)
