from collections import defaultdict

waypoints = 'roygbv'
ordinal = {}
for wp in range(len(waypoints)):
    ordinal[waypoints[wp]] = wp

def get_waypoint_counts(path):
    items_dict = defaultdict(int)
    for p in path:
        items_dict[p] += 1
    return items_dict

def travel(path):
    pos = 0
    dist = 0
    for p in path:
        advance = (ordinal[p] - pos) % len(waypoints)
        pos = ordinal[p]
        dist += advance if advance > 0 else len(waypoints)
    return dist



with open('day2/input', 'r') as input:
    path = input.readline().strip()
    dist = travel(path)
    print(f'distance of path {dist}')

    waypoint_counts = get_waypoint_counts(path)
    longest_path = ''
    for p in 'rvbgyo':
        longest_path += p * waypoint_counts[p]
    print(f'distance of longest path {travel(longest_path)}')
