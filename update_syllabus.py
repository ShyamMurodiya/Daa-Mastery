import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Update Nav Links
nav_target = """                    <ul class="dropdown-menu">
                        <li><a href="units/unit1.html">Unit 1: Foundations</a></li>
                        <li><a href="units/unit2.html">Unit 2: Divide & Conquer</a></li>
                        <li><a href="units/unit3.html">Unit 3: Greedy Algorithms</a></li>
                        <li><a href="units/unit4.html">Unit 4: Dynamic Programming</a></li>
                        <li><a href="units/unit5.html">Unit 5: Backtracking & B&B</a></li>
                    </ul>"""
nav_replacement = """                    <ul class="dropdown-menu">
                        <li><a href="units/unit1.html">Unit I: Introduction</a></li>
                        <li><a href="units/unit2.html">Unit II: Greedy</a></li>
                        <li><a href="units/unit3.html">Unit III: Dynamic Programming</a></li>
                        <li><a href="units/unit4.html">Unit IV: Backtracking & Branch & Bound</a></li>
                        <li><a href="units/unit5.html">Unit V: P vs NP</a></li>
                    </ul>"""
content = content.replace(nav_target, nav_replacement)

# Update Footer Links
footer_target = """                        <h4>Units</h4>
                        <a href="units/unit1.html">Foundations</a>
                        <a href="units/unit2.html">Divide & Conquer</a>
                        <a href="units/unit3.html">Greedy</a>
                        <a href="units/unit4.html">Dynamic Programming</a>
                        <a href="units/unit5.html">Backtracking & B&B</a>"""
footer_replacement = """                        <h4>Units</h4>
                        <a href="units/unit1.html">Unit I: Introduction</a>
                        <a href="units/unit2.html">Unit II: Greedy</a>
                        <a href="units/unit3.html">Unit III: Dynamic Programming</a>
                        <a href="units/unit4.html">Unit IV: Backtracking & Branch & Bound</a>
                        <a href="units/unit5.html">Unit V: P vs NP</a>"""
content = content.replace(footer_target, footer_replacement)

# Update Unit Cards
unit1_start = content.find('<!-- Unit 1 -->')
unit1_end = content.find('<!-- Unit 2 -->')
unit1_card = """                <!-- Unit 1 -->
                <div class="unit-card" data-unit="1" id="unit1Card">
                    <div class="unit-number">I</div>
                    <div class="unit-content">
                        <h3>Introduction & Divide and Conquer</h3>
                        <p class="unit-prereq">Prerequisites: Basic Math</p>
                        <ul class="topic-list">
                            <li>
                                <span class="topic-icon">⏱️</span>
                                <div>
                                    <strong>Analysis of Algorithms</strong>
                                    <span>Time/Space Complexity</span>
                                </div>
                            </li>
                            <li>
                                <span class="topic-icon">🧮</span>
                                <div>
                                    <strong>Mathematical Tools</strong>
                                    <span>Recurrence Relations, Asymptotic Notation (O, Θ, Ω)</span>
                                </div>
                            </li>
                            <li>
                                <span class="topic-icon">🔍</span>
                                <div>
                                    <strong>Divide & Conquer</strong>
                                    <span>Binary Search, Merge Sort, Quick Sort, Strassen's Matrix Multiplication</span>
                                </div>
                            </li>
                        </ul>
                        <a href="units/unit1.html" class="unit-link">Study Unit I →</a>
                    </div>
                </div>

"""
content = content[:unit1_start] + unit1_card + content[unit1_end:]

unit2_start = content.find('<!-- Unit 2 -->')
unit2_end = content.find('<!-- Unit 3 -->')
unit2_card = """                <!-- Unit 2 -->
                <div class="unit-card" data-unit="2" id="unit2Card">
                    <div class="unit-number">II</div>
                    <div class="unit-content">
                        <h3>Greedy Algorithms</h3>
                        <p class="unit-prereq">Prerequisites: Unit I (Complexity, Sorting)</p>
                        <ul class="topic-list">
                            <li>
                                <span class="topic-icon">💡</span>
                                <div>
                                    <strong>Greedy Method Concept</strong>
                                    <span>Greedy choice property</span>
                                </div>
                            </li>
                            <li>
                                <span class="topic-icon">🎒</span>
                                <div>
                                    <strong>Core Applications</strong>
                                    <span>Knapsack, Job Sequencing, Optimal Merge</span>
                                </div>
                            </li>
                            <li>
                                <span class="topic-icon">🌳</span>
                                <div>
                                    <strong>Graph & Tree Applications</strong>
                                    <span>Huffman Coding, MST (Kruskal/Prim), Shortest Path (Dijkstra)</span>
                                </div>
                            </li>
                        </ul>
                        <a href="units/unit2.html" class="unit-link">Study Unit II →</a>
                    </div>
                </div>

"""
content = content[:unit2_start] + unit2_card + content[unit2_end:]

unit3_start = content.find('<!-- Unit 3 -->')
unit3_end = content.find('<!-- Unit 4 -->')
unit3_card = """                <!-- Unit 3 -->
                <div class="unit-card" data-unit="3" id="unit3Card">
                    <div class="unit-number">III</div>
                    <div class="unit-content">
                        <h3>Dynamic Programming</h3>
                        <p class="unit-prereq">Prerequisites: Unit I & II</p>
                        <ul class="topic-list">
                            <li>
                                <span class="topic-icon">🧩</span>
                                <div>
                                    <strong>DP Concept</strong>
                                    <span>Optimal substructure, overlapping subproblems</span>
                                </div>
                            </li>
                            <li>
                                <span class="topic-icon">🎒</span>
                                <div>
                                    <strong>Classic DP Problems</strong>
                                    <span>0/1 Knapsack, Optimal BST</span>
                                </div>
                            </li>
                            <li>
                                <span class="topic-icon">🛤️</span>
                                <div>
                                    <strong>Graph DP Problems</strong>
                                    <span>Multistage Graph, Floyd-Warshall, Bellman-Ford</span>
                                </div>
                            </li>
                        </ul>
                        <a href="units/unit3.html" class="unit-link">Study Unit III →</a>
                    </div>
                </div>

"""
content = content[:unit3_start] + unit3_card + content[unit3_end:]

unit4_start = content.find('<!-- Unit 4 -->')
unit4_end = content.find('<!-- Unit 5 -->')
unit4_card = """                <!-- Unit 4 -->
                <div class="unit-card" data-unit="4" id="unit4Card">
                    <div class="unit-number">IV</div>
                    <div class="unit-content">
                        <h3>Backtracking & Branch and Bound</h3>
                        <p class="unit-prereq">Prerequisites: Unit I-III</p>
                        <ul class="topic-list">
                            <li>
                                <span class="topic-icon">🔙</span>
                                <div>
                                    <strong>Backtracking</strong>
                                    <span>N-Queens, Hamiltonian Cycle, Graph Coloring, 15 Puzzle</span>
                                </div>
                            </li>
                            <li>
                                <span class="topic-icon">📦</span>
                                <div>
                                    <strong>Branch & Bound</strong>
                                    <span>Traveling Salesman Problem (TSP)</span>
                                </div>
                            </li>
                            <li>
                                <span class="topic-icon">🕸️</span>
                                <div>
                                    <strong>Other Important Concepts</strong>
                                    <span>Lower Bound Theory, Graph Traversal</span>
                                </div>
                            </li>
                        </ul>
                        <a href="units/unit4.html" class="unit-link">Study Unit IV →</a>
                    </div>
                </div>

"""
content = content[:unit4_start] + unit4_card + content[unit4_end:]

unit5_start = content.find('<!-- Unit 5 -->')
unit5_end = content.find('            </div>\n        </div>\n    </section>\n\n    <!-- Features Grid -->')
unit5_card = """                <!-- Unit 5 -->
                <div class="unit-card" data-unit="5" id="unit5Card">
                    <div class="unit-number">V</div>
                    <div class="unit-content">
                        <h3>P vs NP</h3>
                        <p class="unit-prereq">Prerequisites: Unit I-IV</p>
                        <ul class="topic-list">
                            <li>
                                <span class="topic-icon">⚡</span>
                                <div>
                                    <strong>Concepts</strong>
                                    <span>P, NP complexities</span>
                                </div>
                            </li>
                            <li>
                                <span class="topic-icon">🔴</span>
                                <div>
                                    <strong>Types</strong>
                                    <span>NP-Hard, NP-Complete</span>
                                </div>
                            </li>
                            <li>
                                <span class="topic-icon">🔁</span>
                                <div>
                                    <strong>Techniques</strong>
                                    <span>Polynomial Reduction</span>
                                </div>
                            </li>
                        </ul>
                        <a href="units/unit5.html" class="unit-link">Study Unit V →</a>
                    </div>
                </div>
"""
content = content[:unit5_start] + unit5_card + content[unit5_end:]

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated index.html successfully.")
