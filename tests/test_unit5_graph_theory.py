"""
Unit Tests for SmartLib AI - Unit 5: Graph Theory Module
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)
"""

import unittest
import networkx as nx
from modules.unit5_graph_theory import (
    parse_edge_input,
    create_and_analyze_graph,
    run_bfs,
    run_dfs,
    run_dijkstra_shortest_path,
    compute_minimum_spanning_tree,
    generate_huffman_coding,
    get_library_graph_presets,
    draw_library_graph,
    analyze_blocks_and_cutpoints,
    draw_blocks_and_cutpoint_graphs,
)


class TestUnit5GraphTheory(unittest.TestCase):
    """Test suite for Graph Theory algorithms and metrics."""

    def setUp(self):
        self.vertices = ["A", "B", "C", "D", "E"]
        self.edges_undirected = [
            ("A", "B", 4.0),
            ("A", "C", 2.0),
            ("B", "C", 1.0),
            ("B", "D", 5.0),
            ("C", "D", 8.0),
            ("D", "E", 3.0),
        ]

    def test_create_and_analyze_undirected_graph(self):
        """Test undirected graph construction, handshaking lemma, and connectivity."""
        res = create_and_analyze_graph(self.vertices, self.edges_undirected, is_directed=False)
        self.assertEqual(res["num_vertices"], 5)
        self.assertEqual(res["num_edges"], 6)
        self.assertTrue(res["handshaking_valid"])
        self.assertEqual(res["handshaking_sum"], 12)
        self.assertTrue(res["is_connected"])
        self.assertEqual(res["num_components"], 1)
        # Degree of A: B, C -> 2
        # Degree of B: A, C, D -> 3
        # Degree of C: A, B, D -> 3
        # Degree of D: B, C, E -> 3
        # Degree of E: D -> 1
        # Sum = 2 + 3 + 3 + 3 + 1 = 12 = 2 * 6
        self.assertEqual(res["degree_sequence"], [3, 3, 3, 2, 1])

    def test_create_and_analyze_directed_graph(self):
        """Test directed graph construction, in/out degrees, and handshaking."""
        edges_dir = [
            ("A", "B", 1.0),
            ("B", "C", 2.0),
            ("C", "A", 3.0),
            ("C", "D", 4.0),
        ]
        res = create_and_analyze_graph(["A", "B", "C", "D"], edges_dir, is_directed=True)
        self.assertEqual(res["num_vertices"], 4)
        self.assertEqual(res["num_edges"], 4)
        self.assertTrue(res["handshaking_valid"])
        self.assertTrue(res["is_directed"])

    def test_graph_validation_unknown_vertex_raises(self):
        """Test that edges containing undefined vertices raise ValueError."""
        with self.assertRaises(ValueError):
            create_and_analyze_graph(["A", "B"], [("A", "Z", 1.0)])

    def test_graph_validation_negative_edge_weight_raises_in_dijkstra(self):
        """Test that negative edge weights are rejected by Dijkstra's algorithm."""
        edges = [("A", "B", -2.0), ("B", "C", 3.0)]
        res = create_and_analyze_graph(["A", "B", "C"], edges)
        with self.assertRaises(ValueError):
            run_dijkstra_shortest_path(res["graph"], "A", "C")

    def test_bfs_traversal(self):
        """Test BFS traversal order and coverage."""
        res = create_and_analyze_graph(self.vertices, self.edges_undirected)
        bfs_res = run_bfs(res["graph"], "A")
        self.assertEqual(bfs_res["source"], "A")
        self.assertEqual(bfs_res["traversal_order"][0], "A")
        self.assertEqual(len(bfs_res["traversal_order"]), 5)
        # Immediate neighbors of A are B and C
        self.assertIn(bfs_res["traversal_order"][1], ["B", "C"])
        self.assertIn(bfs_res["traversal_order"][2], ["B", "C"])

    def test_dfs_traversal(self):
        """Test DFS traversal order and tree edges."""
        res = create_and_analyze_graph(self.vertices, self.edges_undirected)
        dfs_res = run_dfs(res["graph"], "A")
        self.assertEqual(dfs_res["source"], "A")
        self.assertEqual(dfs_res["traversal_order"][0], "A")
        self.assertEqual(len(dfs_res["traversal_order"]), 5)

    def test_dijkstra_shortest_path(self):
        """Test shortest path computation using Dijkstra's algorithm."""
        res = create_and_analyze_graph(self.vertices, self.edges_undirected)
        # Paths from A to D:
        # A -> B -> D: 4 + 5 = 9
        # A -> C -> B -> D: 2 + 1 + 5 = 8
        # A -> C -> D: 2 + 8 = 10
        # Optimal path is A -> C -> B -> D with length 8.0
        dijk = run_dijkstra_shortest_path(res["graph"], "A", "D")
        self.assertTrue(dijk["is_reachable"])
        self.assertEqual(dijk["total_distance"], 8.0)
        self.assertEqual(dijk["path"], ["A", "C", "B", "D"])

    def test_dijkstra_unreachable_target(self):
        """Test Dijkstra handling when target is disconnected."""
        vertices = ["A", "B", "Disconnected"]
        edges = [("A", "B", 1.0)]
        res = create_and_analyze_graph(vertices, edges)
        dijk = run_dijkstra_shortest_path(res["graph"], "A", "Disconnected")
        self.assertFalse(dijk["is_reachable"])
        self.assertEqual(dijk["total_distance"], float("inf"))
        self.assertEqual(dijk["path"], [])

    def test_minimum_spanning_tree(self):
        """Test MST construction for connected graph."""
        res = create_and_analyze_graph(self.vertices, self.edges_undirected)
        mst = compute_minimum_spanning_tree(res["graph"])
        self.assertEqual(mst["num_edges"], 4)  # |V| - 1 = 4
        # Optimal edges: (B, C, 1), (A, C, 2), (D, E, 3), (B, D, 5) -> total = 11.0
        self.assertEqual(mst["total_weight"], 11.0)

    def test_minimum_spanning_tree_directed_raises(self):
        """Test that MST on a directed graph raises ValueError."""
        res = create_and_analyze_graph(["A", "B"], [("A", "B", 1.0)], is_directed=True)
        with self.assertRaises(ValueError):
            compute_minimum_spanning_tree(res["graph"])

    def test_huffman_coding_typical_text(self):
        """Test Huffman coding prefix-free property, reversibility, and compression."""
        text = "DISCRETE STRUCTURES SMARTLIB"
        huff = generate_huffman_coding(text)
        self.assertEqual(huff["text"], text)
        self.assertEqual(huff["decoded_text"], text)
        self.assertEqual(len(huff["encoded_bits"]), huff["total_huffman_bits"])
        self.assertLess(huff["total_huffman_bits"], huff["total_fixed_bits"])
        self.assertGreater(huff["compression_ratio_percent"], 0.0)

        # Verify prefix-free property: no codeword is a prefix of another
        codes = list(huff["codewords"].values())
        for i in range(len(codes)):
            for j in range(len(codes)):
                if i != j:
                    self.assertFalse(
                        codes[i].startswith(codes[j]),
                        f"Prefix violation: '{codes[j]}' is a prefix of '{codes[i]}'",
                    )

    def test_huffman_coding_single_character(self):
        """Test Huffman coding edge case with identical repeated characters."""
        text = "AAAAAAA"
        huff = generate_huffman_coding(text)
        self.assertEqual(huff["unique_characters"], 1)
        self.assertEqual(huff["decoded_text"], text)
        self.assertEqual(huff["codewords"]["A"], "0")
        self.assertEqual(huff["encoded_bits"], "0000000")

    def test_huffman_coding_empty_string_raises(self):
        """Test that empty string input raises ValueError."""
        with self.assertRaises(ValueError):
            generate_huffman_coding("")

    def test_library_graph_presets_and_drawing(self):
        """Test catalog presets and Matplotlib graph visualization rendering."""
        presets = get_library_graph_presets()
        self.assertIn("Library Section Floor Navigation (Weighted Dijkstra)", presets)
        preset = presets["Library Section Floor Navigation (Weighted Dijkstra)"]
        res = create_and_analyze_graph(preset["vertices"], preset["edges"], preset["is_directed"])
        fig = draw_library_graph(res["graph"], highlight_nodes=["Entrance", "Circulation"], title="Floor Plan")
        self.assertIsNotNone(fig)


    def test_parse_edge_input_formats(self):
        """Test parsing of edge strings across multiple supported delimiter formats."""
        # Double-dash with weight
        u, v, w = parse_edge_input("Reading-Hall -- Digital-Lab: 3.5")
        self.assertEqual(u, "Reading-Hall")
        self.assertEqual(v, "Digital-Lab")
        self.assertEqual(w, 3.5)

        # Bidirectional <-> format (precedence over ->)
        u, v, w = parse_edge_input("Entrance <-> Circulation: 2.5")
        self.assertEqual(u, "Entrance")
        self.assertEqual(v, "Circulation")
        self.assertEqual(w, 2.5)

        # Bidirectional <-> format with hyphenated compound vertex names
        u, v, w = parse_edge_input("Reading-Hall <-> Digital-Lab: 4.0")
        self.assertEqual(u, "Reading-Hall")
        self.assertEqual(v, "Digital-Lab")
        self.assertEqual(w, 4.0)

        # Arrow directed format
        u, v, w = parse_edge_input("Entrance -> Circulation: 2")
        self.assertEqual(u, "Entrance")
        self.assertEqual(v, "Circulation")
        self.assertEqual(w, 2.0)

        # Comma format
        u, v, w = parse_edge_input("Stacks, Circulation: 1.0")
        self.assertEqual(u, "Stacks")
        self.assertEqual(v, "Circulation")
        self.assertEqual(w, 1.0)

        # Whitespace-padded hyphen
        u, v, w = parse_edge_input("Reading-Hall - Digital-Lab: 3")
        self.assertEqual(u, "Reading-Hall")
        self.assertEqual(v, "Digital-Lab")
        self.assertEqual(w, 3.0)

        # Unpadded hyphen resolved using valid_nodes set
        valid_set = {"Reading-Hall", "Digital-Lab", "Entrance", "Stacks"}
        u, v, w = parse_edge_input("Reading-Hall-Digital-Lab: 3", valid_nodes=valid_set)
        self.assertEqual(u, "Reading-Hall")
        self.assertEqual(v, "Digital-Lab")
        self.assertEqual(w, 3.0)

        # Default weight when omitted
        u, v, w = parse_edge_input("Entrance -- Stacks")
        self.assertEqual(u, "Entrance")
        self.assertEqual(v, "Stacks")
        self.assertEqual(w, 1.0)

    def test_parse_edge_input_bidirectional_delimiter_precedence(self):
        """Test that '<->' delimiter takes precedence over '->' and does not corrupt endpoints."""
        cases = [
            ("A <-> B: 5.5", "A", "B", 5.5),
            ("Reading-Hall <-> Digital-Lab: 4.0", "Reading-Hall", "Digital-Lab", 4.0),
            ("Entrance<->Circulation", "Entrance", "Circulation", 1.0),
            ("Node-1 <-> Node-2: 12", "Node-1", "Node-2", 12.0),
        ]
        for raw, exp_u, exp_v, exp_w in cases:
            u, v, w = parse_edge_input(raw)
            self.assertEqual(u, exp_u, f"Failed start node on {raw}")
            self.assertEqual(v, exp_v, f"Failed end node on {raw}")
            self.assertEqual(w, exp_w, f"Failed weight on {raw}")

    def test_parse_edge_input_invalid_raises(self):
        """Test that malformed edge specifications raise ValueError."""
        with self.assertRaises(ValueError):
            parse_edge_input("")
        with self.assertRaises(ValueError):
            parse_edge_input("Entrance -- Stacks: invalid_weight")
        with self.assertRaises(ValueError):
            parse_edge_input("SingleNodeWithoutDestination: 5")

    def test_graph_construction_with_compound_vertex_names(self):
        """Test building and analyzing graph when vertex names contain hyphens."""
        vertices = ["Entrance", "Stacks", "Reading-Hall", "Circulation", "Digital-Lab"]
        edges = [
            ("Entrance", "Stacks", 4.0),
            ("Entrance", "Circulation", 2.0),
            ("Stacks", "Circulation", 1.0),
            ("Circulation", "Reading-Hall", 5.0),
            ("Stacks", "Reading-Hall", 8.0),
            ("Reading-Hall", "Digital-Lab", 3.0),
        ]
        res = create_and_analyze_graph(vertices, edges, is_directed=False)
        self.assertEqual(res["num_vertices"], 5)
        self.assertEqual(res["num_edges"], 6)
        self.assertTrue(res["handshaking_valid"])
        self.assertTrue(res["is_connected"])
        self.assertIn("Reading-Hall", res["vertices"])
        self.assertIn("Digital-Lab", res["vertices"])

    def test_graph_construction_missing_vertex_raises_exact_message(self):
        """Test that missing/unregistered vertices raise ValueError with exact diagnostic."""
        vertices = ["Entrance", "Stacks", "Reading-Hall", "Circulation", "Digital-Lab"]
        # 'Reading' is missing because the declared vertex is 'Reading-Hall'
        bad_edges = [("Reading", "Digital-Lab", 3.0)]
        with self.assertRaises(ValueError) as ctx:
            create_and_analyze_graph(vertices, bad_edges)
        self.assertIn("Unknown vertex 'Reading' in edge", str(ctx.exception))
        self.assertIn("Must belong to vertex set", str(ctx.exception))


    def test_graph_algorithms_empty_graph(self):
        """Test graph analysis on empty graph G = (V=[], E=[])."""
        res = create_and_analyze_graph([], [])
        self.assertEqual(res["num_vertices"], 0)
        self.assertEqual(res["num_edges"], 0)
        self.assertTrue(res["handshaking_valid"])
        self.assertEqual(res["num_components"], 0)
        self.assertEqual(res["degree_sequence"], [])
        mst = compute_minimum_spanning_tree(res["graph"])
        self.assertEqual(mst["total_weight"], 0.0)
        self.assertEqual(mst["num_edges"], 0)

    def test_graph_algorithms_single_vertex(self):
        """Test BFS, DFS, Dijkstra, and MST on single-vertex graph V={'A'}, E=[]"""
        res = create_and_analyze_graph(["A"], [])
        self.assertEqual(res["num_vertices"], 1)
        self.assertEqual(res["num_edges"], 0)
        self.assertTrue(res["handshaking_valid"])
        self.assertEqual(res["num_components"], 1)

        # BFS on single node
        bfs_res = run_bfs(res["graph"], "A")
        self.assertEqual(bfs_res["traversal_order"], ["A"])
        self.assertEqual(bfs_res["tree_edges"], [])

        # DFS on single node
        dfs_res = run_dfs(res["graph"], "A")
        self.assertEqual(dfs_res["traversal_order"], ["A"])
        self.assertEqual(dfs_res["tree_edges"], [])

        # Dijkstra from A to A
        dijk_res = run_dijkstra_shortest_path(res["graph"], "A", "A")
        self.assertTrue(dijk_res["is_reachable"])
        self.assertEqual(dijk_res["path"], ["A"])
        self.assertEqual(dijk_res["total_distance"], 0.0)

        # MST on single node
        mst_res = compute_minimum_spanning_tree(res["graph"])
        self.assertEqual(mst_res["total_weight"], 0.0)
        self.assertEqual(mst_res["num_edges"], 0)

    def test_blocks_block_graph_and_cutpoint_graph(self):
        """Test biconnected blocks, block graph B(G), cut-point graph C(G), and BC(G)."""
        # Graph with 2 triangles joined by bridge (C - D) -> 3 blocks, 2 cut-points (C, D)
        vertices = ["A", "B", "C", "D", "E", "F"]
        edges = [
            ("A", "B"), ("B", "C"), ("A", "C"),
            ("C", "D"),
            ("D", "E"), ("E", "F"), ("D", "F"),
        ]
        res = create_and_analyze_graph(vertices, edges, is_directed=False)
        bc = analyze_blocks_and_cutpoints(res["graph"])
        self.assertEqual(bc["num_blocks"], 3)
        self.assertEqual(bc["cut_points"], ["C", "D"])
        # Block graph has 3 block nodes and 2 edges (B_left - B_bridge - B_right)
        self.assertEqual(bc["block_graph"].number_of_nodes(), 3)
        self.assertEqual(bc["block_graph"].number_of_edges(), 2)
        # Cut-point graph has nodes C, D connected because both lie in bridge block {C, D}
        self.assertEqual(bc["cutpoint_graph"].number_of_nodes(), 2)
        self.assertTrue(bc["cutpoint_graph"].has_edge("C", "D"))
        # Block-cutpoint graph is a tree on 3+2=5 nodes with 4 edges
        self.assertEqual(bc["block_cutpoint_graph"].number_of_nodes(), 5)
        self.assertEqual(bc["block_cutpoint_graph"].number_of_edges(), 4)
        fig = draw_blocks_and_cutpoint_graphs(bc)
        self.assertIsNotNone(fig)

    def test_blocks_directed_graph_raises_and_empty_ok(self):
        """Directed graphs raise ValueError; empty undirected graph returns 0 blocks."""
        dir_g = create_and_analyze_graph(["A", "B"], [("A", "B")], is_directed=True)["graph"]
        with self.assertRaises(ValueError):
            analyze_blocks_and_cutpoints(dir_g)

        empty_g = create_and_analyze_graph([], [], is_directed=False)["graph"]
        bc_empty = analyze_blocks_and_cutpoints(empty_g)
        self.assertEqual(bc_empty["num_blocks"], 0)
        self.assertEqual(bc_empty["cut_points"], [])


if __name__ == "__main__":
    unittest.main()

