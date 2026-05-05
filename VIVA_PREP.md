# AI Practical Viva Preparation

This guide is based on `AI Lab Manual.docx` and the Python practicals in this folder.

## Assignment 1: BFS and DFS

Aim: Implement Breadth First Search and recursive Depth First Search on an undirected graph.

Key points:
- BFS uses a queue and visits level by level.
- DFS uses recursion or a stack and goes deep before backtracking.
- A visited set is required because graphs can contain cycles.
- BFS is complete and optimal when all edge costs are equal.
- DFS uses less memory than BFS but may not find the shortest path.

Expected viva:
- Time complexity of BFS: `O(V + E)`.
- Space complexity of BFS: `O(V)`.
- Time complexity of DFS: `O(V + E)`.
- DFS is like depth-limited search with limit infinity because it keeps expanding down a branch until no deeper node is available.
- Difference: BFS explores shallow nodes first, DFS explores deepest nodes first.

## Assignment 2: A* Search

Aim: Implement A* algorithm for a game/path-finding problem.

Key points:
- A* selects the node with minimum `f(n)`.
- `f(n) = g(n) + h(n)`.
- `g(n)` is actual cost from start to current node.
- `h(n)` is estimated cost from current node to goal.
- In grid movement, Manhattan distance is used when movement is allowed in four directions.
- If `h(n) = 0`, A* behaves like Dijkstra's algorithm.

Expected viva:
- A heuristic is a smart estimate used to guide the search.
- A* is preferred because it uses both actual cost and estimated future cost.
- Open list stores generated nodes that are not fully explored.
- Closed list stores already explored nodes.
- A* is optimal if the heuristic is admissible, meaning it never overestimates the true cost.

## Assignment 3: Greedy Algorithms

Manual options include selection sort, MST, single-source shortest path, job scheduling, Prim's, Kruskal's, and Dijkstra's.

Selection sort:
- Repeatedly selects the minimum element from the unsorted part.
- Time complexity is `O(n^2)`.
- It is in-place and simple, but not efficient for large data.

Prim's algorithm:
- Builds MST by starting from one vertex and repeatedly selecting the minimum edge that connects the tree to a new vertex.
- Uses a priority queue in the practical.
- Time complexity with heap is `O(E log V)`.

Kruskal's algorithm:
- Sorts all edges by weight and selects edges that do not form a cycle.
- Uses Union-Find to detect cycles.
- Time complexity is mainly `O(E log E)` due to sorting.

Dijkstra's algorithm:
- Greedy single-source shortest path algorithm.
- Works only with non-negative edge weights.
- Repeatedly finalizes the vertex with minimum known distance.

## Assignment 4: N-Queens CSP

Aim: Solve N-Queens using backtracking with branch and bound.

Key points:
- CSP means Constraint Satisfaction Problem.
- Variables are queen columns.
- Domain is possible rows.
- Constraints: no two queens share a row, column, or diagonal.
- Branch and bound avoids exploring branches that already violate constraints.
- Diagonal checks:
  - Slash diagonal: `row + col`.
  - Backslash diagonal: `row - col + n - 1`.

Expected viva:
- Backtracking tries a choice, recurses, and undoes the choice if it fails.
- Branch and bound improves backtracking by pruning invalid states early.
- For 4-Queens, there are 2 valid solutions.

## Assignment 5: Chatbot

Aim: Develop an elementary chatbot for customer interaction.

Key points:
- The practical uses a rule-based chatbot.
- It matches keywords in user input and returns predefined responses.
- It can answer greetings, prices, timings, orders, returns, and delivery queries.

Expected viva:
- A chatbot is a program that simulates conversation with users.
- Rule-based chatbots are simple but limited.
- AI chatbots can understand intent better using NLP and machine learning.
- Benefits: 24/7 availability, faster support, lower cost, handles repeated queries.

## Assignment 6: Expert System

Aim: Implement an expert system for hospitals and medical facilities.

Key points:
- Expert systems imitate decision-making of a human expert.
- Main components: knowledge base, inference engine, and user interface.
- The practical uses symptom rules to suggest a disease and doctor.
- Inference method used here is forward matching: user symptoms are matched against rule conditions.

Expected viva:
- Knowledge base stores facts and rules.
- Inference engine applies rules to facts to reach a conclusion.
- Expert systems are domain-specific.
- Advantages: reliable, fast, consistent, useful in risky areas.
- Limitations: cannot learn by itself, depends on quality of knowledge base, costly to maintain.

## Last-Minute Practical Checklist

- Run each file with `python filename.py`.
- Be ready to explain the data structure used in each practical.
- Be ready to dry-run BFS, DFS, A*, Prim's, and N-Queens on paper.
- For viva, always state aim, algorithm idea, data structures, complexity, output, and limitations.
