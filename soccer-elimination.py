
import sys

sys.setrecursionlimit(10000)

def ford_fulkerson(capacity_matrix, source_node, sink_node):
    num_nodes = len(capacity_matrix)
    # Create graph
    graph = [row[:] for row in capacity_matrix]
    max_flow_value = 0
    predecessors = [-1] * num_nodes

    def dfs(current_node):
        for neighbor_node in range(num_nodes):
            if predecessors[neighbor_node] == -1 and graph[current_node][neighbor_node] > 0:
                predecessors[neighbor_node] = current_node
                if neighbor_node == sink_node or dfs(neighbor_node):
                    return True
        return False

    # Flows while an augmenting path exists
    while True:
        predecessors = [-1] * num_nodes
        predecessors[source_node] = source_node
        if not dfs(source_node):
            break
        # Find bottleneck capacity along the path
        path_flow = float('inf')
        trace_node = sink_node
        while trace_node != source_node:
            prev_node = predecessors[trace_node]
            path_flow = min(path_flow, graph[prev_node][trace_node])
            trace_node = prev_node
        # Update capacities along the path
        trace_node = sink_node
        while trace_node != source_node:
            prev_node = predecessors[trace_node]
            graph[prev_node][trace_node] -= path_flow
            graph[trace_node][prev_node] += path_flow
            trace_node = prev_node
        max_flow_value += path_flow

    return max_flow_value


def main():
    read_line = sys.stdin.readline
    num_teams = int(read_line().strip())
    team_names = []
    current_scores = []
    for _ in range(num_teams):
        team_name = read_line().strip()
        team_score = int(read_line().strip())
        team_names.append(team_name)
        current_scores.append(team_score)
    team_to_index = {team_names[idx]: idx for idx in range(num_teams)}

    num_matches = int(read_line().strip())
    match_list = []
    for _ in range(num_matches):
        first_team = read_line().strip()
        second_team = read_line().strip()
        match_list.append((team_to_index[first_team], team_to_index[second_team]))

    # Count remaining games per team
    remaining_games_count = [0] * num_teams
    for team_x, team_y in match_list:
        remaining_games_count[team_x] += 1
        remaining_games_count[team_y] += 1

    non_eliminated_teams = []
    eliminated_teams = []
    highest_score = max(current_scores)
    INFINITE_CAPACITY = 4000

    for candidate_index in range(num_teams):
        # Quick elimination check by points
        max_possible_points = current_scores[candidate_index] + 3 * remaining_games_count[candidate_index]
        if max_possible_points < highest_score:
            eliminated_teams.append((team_names[candidate_index], current_scores[candidate_index], "as it cannot catch up"))
            continue

        # Build flow network excluding the candidate team
        filtered_matches = [
            (team_x, team_y) for (team_x, team_y) in match_list
            if team_x != candidate_index and team_y != candidate_index
        ]
        num_filtered_matches = len(filtered_matches)
        source_node = 0
        match_node_start = 1
        team_node_start = match_node_start + num_filtered_matches
        sink_node = team_node_start + (num_teams - 1)
        total_nodes = sink_node + 1

        # Initialize matrix for the flow network
        capacity_matrix = [[0] * total_nodes for _ in range(total_nodes)]

        # Map each remaining team (excluding candidate) to a node index
        other_team_indices = [idx for idx in range(num_teams) if idx != candidate_index]
        team_node_map = {other_team_indices[i]: team_node_start + i for i in range(len(other_team_indices))}

        # Connect source to match nodes
        for match_idx, (team_x, team_y) in enumerate(filtered_matches):
            match_node = match_node_start + match_idx
            capacity_matrix[source_node][match_node] = 3
            capacity_matrix[match_node][team_node_map[team_x]] = INFINITE_CAPACITY
            capacity_matrix[match_node][team_node_map[team_y]] = INFINITE_CAPACITY

        # Connect team nodes to sink
        for team_idx in other_team_indices:
            capacity_matrix[team_node_map[team_idx]][sink_node] = max_possible_points - current_scores[team_idx]

        total_match_capacity = 3 * num_filtered_matches
        flow_value = ford_fulkerson(capacity_matrix, source_node, sink_node)

        if flow_value == total_match_capacity:
            non_eliminated_teams.append((team_names[candidate_index], current_scores[candidate_index], flow_value))
        else:
            eliminated_teams.append((team_names[candidate_index], current_scores[candidate_index], "due to smaller max flow"))

    # Sort results by current score descending
    non_eliminated_sorted = sorted(non_eliminated_teams, key=lambda entry: entry[1], reverse=True)
    eliminated_sorted = sorted(eliminated_teams, key=lambda entry: entry[1], reverse=True)

    # Output results
    print("Teams still challenging are...")
    for team_name, team_score, flow_val in non_eliminated_sorted:
        print(f"{team_name} {team_score} (flow = {flow_val})")

    print()
    print("Teams that have been eliminated are...")
    for team_name, team_score, elimination_reason in eliminated_sorted:
        print(f"{team_name} {team_score} ({elimination_reason})")

if __name__ == "__main__":
    main()
