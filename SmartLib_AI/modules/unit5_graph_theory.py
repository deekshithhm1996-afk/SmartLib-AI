"""
SmartLib AI - Unit 5: Graph Theory Module
Institution: GM University, Davanagere
Course: Discrete Structures for Computing (UE25CS2301)

Features:
1. Graph Fundamentals & Representations:
   - Undirected, Directed, Weighted, Simple graphs.
   - Adjacency matrix, adjacency list, degree sequence.
   - Handshaking Lemma verification: sum(deg(v)) = 2 * |E|.
2. Connectivity & Topology:
   - Connected components, bridges, articulation points (cut vertices).
3. Graph Traversal & Path Algorithms:
   - Breadth-First Search (BFS)
   - Depth-First Search (DFS)
   - Dijkstra's Single-Source Shortest Path (with non-negative weight validation)
   - Minimum Spanning Tree (Kruskal/Prim)
4. Information Theory & Prefix Codes:
   - Huffman Coding tree construction
   - Frequency table derivation
   - Encoding & decoding
   - Fixed-length vs. variable-length compression ratio comparison.
5. Library-Specific Graph Presets & Visualizations via NetworkX & Matplotlib.
"""

from __future__ import annotations
import heapq
import math
from typing import Any, Dict, List, Optional, Set, Tuple, Union
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd


# ==============================================================================
# 1. GRAPH CREATION & PROPERTY ANALYSIS
# ==============================================================================

def parse_edge_input(
    edge_str: str,
    valid_nodes: Optional[Set[str]] = None,
) -> Tuple[str, str, float]:
    """
    Parse a textual edge specification into a tuple (u, v, weight).

    Supported formats:
      - 'u -- v : w' or 'u -- v' (undirected double-dash)
      - 'u -> v : w' or 'u -> v' (directed arrow)
      - 'u <-> v : w' or 'u <-> v' (bidirectional)
      - 'u, v : w' or 'u, v' (comma-separated)
      - 'u - v : w' or 'u - v' (whitespace-padded hyphen)
      - 'u-v: w' or 'u-v' (single-hyphen, disambiguated via valid_nodes if nodes contain hyphens)

    Raises:
      ValueError if the string is empty or cannot be parsed into two endpoints.
    """
    if not edge_str or not edge_str.strip():
        raise ValueError("Edge string cannot be empty.")

    line = edge_str.strip()

    # Weight extraction (: weight)
    weight = 1.0
    if ":" in line:
        edge_part, w_part = line.rsplit(":", 1)
        w_part = w_part.strip()
        try:
            weight = float(w_part)
        except (ValueError, TypeError):
            raise ValueError(f"Invalid numeric edge weight '{w_part}' in '{edge_str}'.")
    else:
        edge_part = line

    edge_part = edge_part.strip()

    # Endpoint parsing
    u, v = "", ""
    if "<->" in edge_part:
        parts = edge_part.split("<->", 1)
        u, v = parts[0], parts[1]
    elif "->" in edge_part:
        parts = edge_part.split("->", 1)
        u, v = parts[0], parts[1]
    elif "--" in edge_part:
        parts = edge_part.split("--", 1)
        u, v = parts[0], parts[1]
    elif "," in edge_part:
        parts = edge_part.split(",", 1)
        u, v = parts[0], parts[1]
    elif " - " in edge_part:
        parts = edge_part.split(" - ", 1)
        u, v = parts[0], parts[1]
    elif valid_nodes and "-" in edge_part:
        # Match candidate u from valid_nodes (longest first) where remainder is also in valid_nodes
        matched = False
        for cand in sorted(valid_nodes, key=len, reverse=True):
            if edge_part.startswith(cand + "-"):
                rem = edge_part[len(cand) + 1:].strip()
                if rem in valid_nodes:
                    u, v = cand, rem
                    matched = True
                    break
        if not matched:
            parts = edge_part.split("-", 1)
            u, v = parts[0], parts[1]
    elif "-" in edge_part:
        parts = edge_part.split("-", 1)
        u, v = parts[0], parts[1]
    else:
        parts = edge_part.split()
        if len(parts) >= 2:
            u, v = parts[0], parts[1]
        else:
            raise ValueError(f"Cannot parse endpoints from edge expression '{edge_part}'. Expected 'u -- v', 'u -> v', 'u, v', or 'u - v'.")

    u = u.strip()
    v = v.strip()
    if not u or not v:
        raise ValueError(f"Edge must connect two non-empty vertices, got '{u}' and '{v}'.")

    return (u, v, weight)


def create_and_analyze_graph(
    vertices: List[str],
    edges: List[Tuple[Any, ...]],  # (u, v) or (u, v, weight)
    is_directed: bool = False,
) -> Dict[str, Any]:
    """
    Build NetworkX graph from vertices and edges, validating inputs,
    and compute standard graph-theoretic metrics and matrices.
    """
    if vertices is None:
        raise TypeError("Vertices list cannot be None.")

    clean_nodes = list(dict.fromkeys(str(v).strip() for v in vertices if str(v).strip()))
    node_set = set(clean_nodes)

    G = nx.DiGraph() if is_directed else nx.Graph()
    G.add_nodes_from(clean_nodes)

    parsed_edges = []
    for idx, e in enumerate(edges):
        if not isinstance(e, (tuple, list)) or len(e) < 2 or len(e) > 3:
            raise ValueError(f"Edge at index {idx} must be a 2-tuple (u, v) or 3-tuple (u, v, weight). Got {e!r}.")
        u = str(e[0]).strip()
        v = str(e[1]).strip()
        if u not in node_set:
            raise ValueError(f"Unknown vertex '{u}' in edge {e!r}. Must belong to vertex set.")
        if v not in node_set:
            raise ValueError(f"Unknown vertex '{v}' in edge {e!r}. Must belong to vertex set.")

        weight = 1.0
        if len(e) == 3:
            try:
                weight = float(e[2])
            except (ValueError, TypeError):
                raise ValueError(f"Edge weight must be numeric. Got {e[2]!r}.")

        G.add_edge(u, v, weight=weight)
        parsed_edges.append((u, v, weight))

    num_vertices = G.number_of_nodes()
    num_edges = G.number_of_edges()

    # Adjacency matrix
    adj_matrix = nx.to_numpy_array(G, nodelist=clean_nodes, weight="weight")
    df_adj = pd.DataFrame(adj_matrix, index=clean_nodes, columns=clean_nodes)

    # Degrees
    if is_directed:
        in_degrees = dict(G.in_degree())  # type: ignore
        out_degrees = dict(G.out_degree())  # type: ignore
        total_degrees = {n: in_degrees[n] + out_degrees[n] for n in clean_nodes}
        degree_seq = sorted(total_degrees.values(), reverse=True)
        handshaking_sum = sum(in_degrees.values()) + sum(out_degrees.values())
        handshaking_valid = (sum(in_degrees.values()) == num_edges) and (sum(out_degrees.values()) == num_edges)
        handshaking_text = rf"\sum deg^-(v) = \sum deg^+(v) = |E| = {num_edges}"
    else:
        degrees = dict(G.degree())
        degree_seq = sorted(degrees.values(), reverse=True)
        handshaking_sum = sum(degrees.values())
        handshaking_valid = (handshaking_sum == 2 * num_edges)
        handshaking_text = rf"\sum_{{v \in V}} deg(v) = {handshaking_sum} = 2|E| = 2({num_edges})"

    # Connectivity
    if is_directed:
        is_connected = nx.is_weakly_connected(G) if num_vertices > 0 else True
        is_strongly_connected = nx.is_strongly_connected(G) if num_vertices > 0 else True
        num_components = nx.number_weakly_connected_components(G) if num_vertices > 0 else 0
        components = [list(c) for c in nx.weakly_connected_components(G)] if num_vertices > 0 else []
        bridges = []
        articulation_points = []
    else:
        is_connected = nx.is_connected(G) if num_vertices > 0 else True
        is_strongly_connected = is_connected
        num_components = nx.number_connected_components(G) if num_vertices > 0 else 0
        components = [list(c) for c in nx.connected_components(G)] if num_vertices > 0 else []
        bridges = list(nx.bridges(G)) if num_vertices > 0 else []
        articulation_points = list(nx.articulation_points(G)) if num_vertices > 0 else []

    return {
        "graph": G,
        "is_directed": is_directed,
        "vertices": clean_nodes,
        "edges": parsed_edges,
        "num_vertices": num_vertices,
        "num_edges": num_edges,
        "degree_sequence": degree_seq,
        "adjacency_matrix": adj_matrix,
        "df_adjacency": df_adj,
        "handshaking_sum": handshaking_sum,
        "handshaking_valid": handshaking_valid,
        "handshaking_text": handshaking_text,
        "is_connected": is_connected,
        "is_strongly_connected": is_strongly_connected,
        "num_components": num_components,
        "components": components,
        "bridges": bridges,
        "articulation_points": articulation_points,
    }


# ==============================================================================
# 2. GRAPH ALGORITHMS (BFS, DFS, DIJKSTRA, MST)
# ==============================================================================

def run_bfs(G: Union[nx.Graph, nx.DiGraph], source: str) -> Dict[str, Any]:
    """Execute Breadth-First Search (BFS) from source vertex."""
    if source not in G:
        raise ValueError(f"Source vertex '{source}' is not in the graph.")

    visited_order = []
    tree_edges = []
    parent_map = {source: None}

    for u, v in nx.bfs_edges(G, source):
        if u not in visited_order:
            visited_order.append(u)
        if v not in visited_order:
            visited_order.append(v)
        tree_edges.append((u, v))
        parent_map[v] = u

    if source not in visited_order:
        visited_order.insert(0, source)

    return {
        "source": source,
        "traversal_order": visited_order,
        "tree_edges": tree_edges,
        "num_visited": len(visited_order),
    }


def run_dfs(G: Union[nx.Graph, nx.DiGraph], source: str) -> Dict[str, Any]:
    """Execute Depth-First Search (DFS) from source vertex."""
    if source not in G:
        raise ValueError(f"Source vertex '{source}' is not in the graph.")

    visited_order = []
    tree_edges = []

    for u, v in nx.dfs_edges(G, source):
        if u not in visited_order:
            visited_order.append(u)
        if v not in visited_order:
            visited_order.append(v)
        tree_edges.append((u, v))

    if source not in visited_order:
        visited_order.insert(0, source)

    return {
        "source": source,
        "traversal_order": visited_order,
        "tree_edges": tree_edges,
        "num_visited": len(visited_order),
    }


def run_dijkstra_shortest_path(
    G: Union[nx.Graph, nx.DiGraph],
    source: str,
    target: str,
) -> Dict[str, Any]:
    """
    Compute shortest path using Dijkstra's algorithm.
    Validates that all edge weights in the graph are non-negative.
    """
    if source not in G:
        raise ValueError(f"Source vertex '{source}' is not in the graph.")
    if target not in G:
        raise ValueError(f"Target vertex '{target}' is not in the graph.")

    # Validate non-negative edge weights
    for u, v, data in G.edges(data=True):
        w = data.get("weight", 1.0)
        if w < 0:
            raise ValueError(f"Dijkstra's algorithm does not allow negative edge weights (edge ({u}, {v}) has weight {w}).")

    try:
        path = nx.dijkstra_path(G, source, target, weight="weight")
        length = nx.dijkstra_path_length(G, source, target, weight="weight")
        path_edges = list(zip(path[:-1], path[1:]))
        return {
            "source": source,
            "target": target,
            "path": path,
            "path_edges": path_edges,
            "total_distance": round(length, 4),
            "is_reachable": True,
        }
    except nx.NetworkXNoPath:
        return {
            "source": source,
            "target": target,
            "path": [],
            "path_edges": [],
            "total_distance": float("inf"),
            "is_reachable": False,
        }


def compute_minimum_spanning_tree(G: nx.Graph) -> Dict[str, Any]:
    """
    Compute Minimum Spanning Tree (MST) for an undirected weighted graph.
    """
    if G.is_directed():
        raise ValueError("Minimum Spanning Tree is defined for undirected graphs.")
    if G.number_of_nodes() == 0:
        return {
            "mst_edges": [],
            "total_weight": 0.0,
            "num_edges": 0,
        }
    if not nx.is_connected(G):
        raise ValueError("Cannot construct a single Spanning Tree on a disconnected graph.")

    mst_graph = nx.minimum_spanning_tree(G, weight="weight")
    mst_edges = [(u, v, data.get("weight", 1.0)) for u, v, data in mst_graph.edges(data=True)]
    total_weight = sum(w for _, _, w in mst_edges)

    return {
        "mst_edges": mst_edges,
        "total_weight": round(total_weight, 4),
        "num_edges": len(mst_edges),
    }


# ==============================================================================
# 3. PREFIX CODES & HUFFMAN CODING
# ==============================================================================

class HuffmanNode:
    """Node in binary Huffman coding tree."""
    def __init__(self, char: Optional[str], freq: int, left: Optional['HuffmanNode'] = None, right: Optional['HuffmanNode'] = None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right

    def __lt__(self, other: 'HuffmanNode') -> bool:
        return self.freq < other.freq


def generate_huffman_coding(text: str) -> Dict[str, Any]:
    """
    Construct prefix-free Huffman Code for input text.
    Returns:
    - Frequency table
    - Variable-length binary codewords for each character
    - Encoded binary bitstring
    - Decoded text verification
    - Fixed-length vs. variable-length compression metrics.
    """
    if not text:
        raise ValueError("Input text cannot be empty.")

    # 1. Frequency count
    freq_map: Dict[str, int] = {}
    for ch in text:
        freq_map[ch] = freq_map.get(ch, 0) + 1

    # Single character corner case
    if len(freq_map) == 1:
        single_char = list(freq_map.keys())[0]
        codewords = {single_char: "0"}
        encoded_bits = "0" * len(text)
        fixed_bits_per_char = 1
        total_fixed_bits = len(text) * 1
        total_huffman_bits = len(encoded_bits)
        ratio = (1.0 - total_huffman_bits / total_fixed_bits) * 100.0 if total_fixed_bits > 0 else 0.0

        return {
            "text": text,
            "frequencies": freq_map,
            "codewords": codewords,
            "encoded_bits": encoded_bits,
            "decoded_text": text,
            "total_characters": len(text),
            "unique_characters": 1,
            "fixed_bits_per_char": fixed_bits_per_char,
            "total_fixed_bits": total_fixed_bits,
            "total_huffman_bits": total_huffman_bits,
            "compression_ratio_percent": round(ratio, 2),
            "average_code_length": 1.0,
        }

    # 2. Build Min-Heap
    heap: List[HuffmanNode] = [HuffmanNode(char=ch, freq=f) for ch, f in freq_map.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        n1 = heapq.heappop(heap)
        n2 = heapq.heappop(heap)
        parent = HuffmanNode(char=None, freq=n1.freq + n2.freq, left=n1, right=n2)
        heapq.heappush(heap, parent)

    root = heap[0]

    # 3. Traverse tree to assign prefix-free binary codes
    codewords: Dict[str, str] = {}

    def _traverse(node: Optional[HuffmanNode], current_code: str):
        if not node:
            return
        if node.char is not None:
            codewords[node.char] = current_code
            return
        _traverse(node.left, current_code + "0")
        _traverse(node.right, current_code + "1")

    _traverse(root, "")

    # 4. Encode message
    encoded_bits = "".join(codewords[ch] for ch in text)

    # 5. Decode to verify reversibility
    decoded_chars = []
    curr = root
    for bit in encoded_bits:
        curr = curr.left if bit == "0" else curr.right
        if curr and curr.char is not None:
            decoded_chars.append(curr.char)
            curr = root
    decoded_text = "".join(decoded_chars)

    # 6. Comparative Compression Metrics
    num_unique = len(freq_map)
    fixed_bits_per_char = max(1, math.ceil(math.log2(num_unique)))
    total_fixed_bits = len(text) * fixed_bits_per_char
    total_huffman_bits = len(encoded_bits)
    avg_len = total_huffman_bits / len(text)
    compression_percent = (1.0 - (total_huffman_bits / total_fixed_bits)) * 100.0 if total_fixed_bits > 0 else 0.0

    return {
        "text": text,
        "frequencies": freq_map,
        "codewords": codewords,
        "encoded_bits": encoded_bits,
        "decoded_text": decoded_text,
        "total_characters": len(text),
        "unique_characters": num_unique,
        "fixed_bits_per_char": fixed_bits_per_char,
        "total_fixed_bits": total_fixed_bits,
        "total_huffman_bits": total_huffman_bits,
        "compression_ratio_percent": round(compression_percent, 2),
        "average_code_length": round(avg_len, 3),
    }


# ==============================================================================
# 4. LIBRARY GRAPH PRESETS & VISUALIZATION
# ==============================================================================

def get_library_graph_presets() -> Dict[str, Dict[str, Any]]:
    """Return catalog of standardized library network topologies."""
    return {
        "Library Section Floor Navigation (Weighted Dijkstra)": {
            "vertices": ["Entrance", "Circulation", "Math-Stack", "CS-Stack", "AI-Lab", "Reference", "Study-Hall"],
            "edges": [
                ("Entrance", "Circulation", 5.0),
                ("Entrance", "Study-Hall", 8.0),
                ("Circulation", "Math-Stack", 10.0),
                ("Circulation", "CS-Stack", 7.0),
                ("Math-Stack", "CS-Stack", 4.0),
                ("CS-Stack", "AI-Lab", 6.0),
                ("AI-Lab", "Reference", 3.0),
                ("Reference", "Study-Hall", 9.0),
            ],
            "is_directed": False,
            "description": "Floorplan walking distances (meters) between library stacks and desks.",
        },
        "Subject Prerequisite Knowledge Graph (Directed DAG)": {
            "vertices": ["Math-Basics", "Discrete-Math", "Data-Structures", "Algorithms", "AI-Core", "Deep-Learning"],
            "edges": [
                ("Math-Basics", "Discrete-Math", 1.0),
                ("Discrete-Math", "Data-Structures", 1.0),
                ("Data-Structures", "Algorithms", 1.0),
                ("Math-Basics", "AI-Core", 1.0),
                ("Algorithms", "AI-Core", 1.0),
                ("AI-Core", "Deep-Learning", 1.0),
            ],
            "is_directed": True,
            "description": "Directed prerequisite dependency network among library book categories.",
        },
        "Library Campus Inter-Branch Transit Network": {
            "vertices": ["Central-Lib", "Engg-Block", "MBA-Block", "Research-Wing", "Hostel-Hub"],
            "edges": [
                ("Central-Lib", "Engg-Block", 12.0),
                ("Central-Lib", "MBA-Block", 15.0),
                ("Engg-Block", "Research-Wing", 8.0),
                ("MBA-Block", "Research-Wing", 10.0),
                ("Central-Lib", "Hostel-Hub", 20.0),
            ],
            "is_directed": False,
            "description": "Book delivery transit times (minutes) across GM University campus branches.",
        },
    }


def draw_library_graph(
    G: Union[nx.Graph, nx.DiGraph],
    highlight_nodes: Optional[List[str]] = None,
    highlight_edges: Optional[List[Tuple[str, str]]] = None,
    title: str = "Library Network Graph",
) -> plt.Figure:
    """Render aesthetically styled graph diagram using Matplotlib."""
    fig, ax = plt.subplots(figsize=(7.5, 5.0), dpi=120)

    pos = nx.spring_layout(G, seed=42)

    hl_nodes_set = set(highlight_nodes or [])
    hl_edges_set = set(highlight_edges or [])
    if not G.is_directed():
        # Add reciprocal edges for undirected matching
        hl_edges_set.update((v, u) for u, v in list(hl_edges_set))

    # Node colors
    node_colors = ["#F59E0B" if n in hl_nodes_set else "#1E3A8A" for n in G.nodes()]

    # Draw nodes
    nx.draw_networkx_nodes(
        G, pos, ax=ax,
        node_color=node_colors,
        node_size=1500,
        edgecolors="#2563EB",
        linewidths=1.8,
    )

    # Draw labels
    nx.draw_networkx_labels(
        G, pos, ax=ax,
        font_color="#FFFFFF",
        font_size=8.5,
        font_weight="bold",
        font_family="sans-serif",
    )

    # Edge colors
    edge_colors = ["#EF4444" if (u, v) in hl_edges_set else "#64748B" for u, v in G.edges()]
    edge_widths = [3.0 if (u, v) in hl_edges_set else 1.5 for u, v in G.edges()]

    edge_kwargs = {
        "edge_color": edge_colors,
        "width": edge_widths,
        "arrows": G.is_directed(),
    }
    if G.is_directed():
        edge_kwargs["arrowsize"] = 14

    nx.draw_networkx_edges(G, pos, ax=ax, **edge_kwargs)

    # Edge weight labels
    weights = nx.get_edge_attributes(G, "weight")
    if weights:
        edge_labels = {e: f"{w:g}" for e, w in weights.items()}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax, font_size=8, font_color="#1E293B")

    ax.set_title(title, fontsize=12, fontweight="bold", color="#0F172A", pad=12)
    ax.axis("off")
    plt.tight_layout()
    return fig


# ==============================================================================
# 5. BLOCKS, BLOCK GRAPHS & CUT-POINT GRAPHS
# ==============================================================================

def analyze_blocks_and_cutpoints(G: nx.Graph) -> Dict[str, Any]:
    """
    Decompose an undirected graph G into its maximal biconnected components (blocks),
    identify cut-points (articulation points), and construct:
      1. Block Graph B(G): nodes are blocks B_i; edge (B_i, B_j) iff B_i ∩ B_j != empty.
      2. Cut-Point Graph C(G): nodes are cut-points; edge (u, v) iff u, v share a block.
      3. Block-Cutpoint Graph BC(G): bipartite graph between blocks and cut-points.
    """
    if G.is_directed():
        raise ValueError("Blocks, block graphs, and cut-point graphs are defined only for undirected graphs.")

    cut_points = sorted(nx.articulation_points(G))
    cut_set = set(cut_points)

    # Collect non-trivial biconnected components plus isolated-vertex trivial blocks
    raw_blocks = [sorted(list(comp)) for comp in nx.biconnected_components(G)]
    for node in G.nodes():
        if G.degree(node) == 0:
            raw_blocks.append([node])
    raw_blocks.sort(key=lambda verts: (verts[0], len(verts)))

    blocks: List[Dict[str, Any]] = []
    block_vertex_sets: Dict[str, Set[str]] = {}

    for idx, verts in enumerate(raw_blocks, start=1):
        b_name = f"B{idx}"
        v_set = set(verts)
        b_edges = [
            tuple(sorted((u, v)))
            for u, v in G.edges()
            if u in v_set and v in v_set
        ]
        blocks.append({
            "name": b_name,
            "vertices": verts,
            "edges": sorted(set(b_edges)),
            "num_vertices": len(verts),
            "num_edges": len(set(b_edges)),
            "is_bridge_block": len(verts) == 2 and len(b_edges) == 1,
            "is_isolated_block": len(verts) == 1,
            "cutpoints": sorted(v for v in verts if v in cut_set),
        })
        block_vertex_sets[b_name] = v_set

    # 1. Block Graph B(G)
    block_graph = nx.Graph()
    for b in blocks:
        block_graph.add_node(b["name"], vertices=b["vertices"])
    for i in range(len(blocks)):
        for j in range(i + 1, len(blocks)):
            b1 = blocks[i]["name"]
            b2 = blocks[j]["name"]
            shared = sorted(block_vertex_sets[b1] & block_vertex_sets[b2])
            if shared:
                block_graph.add_edge(b1, b2, shared_cutpoints=shared)

    # 2. Cut-Point Graph C(G)
    cutpoint_graph = nx.Graph()
    cutpoint_graph.add_nodes_from(cut_points)
    for i in range(len(cut_points)):
        for j in range(i + 1, len(cut_points)):
            u, v = cut_points[i], cut_points[j]
            containing = [b["name"] for b in blocks if u in block_vertex_sets[b["name"]] and v in block_vertex_sets[b["name"]]]
            if containing:
                cutpoint_graph.add_edge(u, v, shared_blocks=containing)

    # 3. Block-Cutpoint Graph BC(G)
    block_cutpoint_graph = nx.Graph()
    for b in blocks:
        block_cutpoint_graph.add_node(b["name"], kind="block")
    for cp in cut_points:
        block_cutpoint_graph.add_node(cp, kind="cutpoint")
    for b in blocks:
        for cp in b["cutpoints"]:
            block_cutpoint_graph.add_edge(b["name"], cp)

    return {
        "blocks": blocks,
        "num_blocks": len(blocks),
        "cut_points": cut_points,
        "num_cut_points": len(cut_points),
        "block_graph": block_graph,
        "cutpoint_graph": cutpoint_graph,
        "block_cutpoint_graph": block_cutpoint_graph,
    }


def draw_blocks_and_cutpoint_graphs(analysis: Dict[str, Any]) -> plt.Figure:
    """Render side-by-side visualization of Block Graph B(G), Cut-Point Graph C(G), and Block-Cutpoint Graph BC(G)."""
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.2), dpi=120)

    bg: nx.Graph = analysis["block_graph"]
    cg: nx.Graph = analysis["cutpoint_graph"]
    bcg: nx.Graph = analysis["block_cutpoint_graph"]

    # Panel 1: Block Graph B(G)
    ax = axes[0]
    if bg.number_of_nodes() > 0:
        pos = nx.spring_layout(bg, seed=42)
        nx.draw_networkx_nodes(bg, pos, ax=ax, node_color="#1E3A8A", node_size=900)
        nx.draw_networkx_labels(bg, pos, ax=ax, font_color="white", font_size=8, font_weight="bold")
        nx.draw_networkx_edges(bg, pos, ax=ax, edge_color="#64748B", width=1.8)
    else:
        ax.text(0.5, 0.5, "Empty Graph", ha="center", va="center", transform=ax.transAxes)
    ax.set_title("Block Graph B(G)", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax.axis("off")

    # Panel 2: Cut-Point Graph C(G)
    ax = axes[1]
    if cg.number_of_nodes() > 0:
        pos = nx.spring_layout(cg, seed=42)
        nx.draw_networkx_nodes(cg, pos, ax=ax, node_color="#DC2626", node_size=900)
        nx.draw_networkx_labels(cg, pos, ax=ax, font_color="white", font_size=7.5, font_weight="bold")
        nx.draw_networkx_edges(cg, pos, ax=ax, edge_color="#F59E0B", width=1.8)
    else:
        ax.text(0.5, 0.5, "No Cut-Points\n(Biconnected / Empty)", ha="center", va="center", transform=ax.transAxes, fontsize=9)
    ax.set_title("Cut-Point Graph C(G)", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax.axis("off")

    # Panel 3: Block-Cutpoint Graph BC(G)
    ax = axes[2]
    if bcg.number_of_nodes() > 0:
        pos = nx.spring_layout(bcg, seed=42)
        b_nodes = [n for n, d in bcg.nodes(data=True) if d.get("kind") == "block"]
        c_nodes = [n for n, d in bcg.nodes(data=True) if d.get("kind") == "cutpoint"]
        if b_nodes:
            nx.draw_networkx_nodes(bcg, pos, nodelist=b_nodes, ax=ax, node_color="#1E3A8A", node_shape="s", node_size=750)
        if c_nodes:
            nx.draw_networkx_nodes(bcg, pos, nodelist=c_nodes, ax=ax, node_color="#DC2626", node_shape="o", node_size=750)
        nx.draw_networkx_labels(bcg, pos, ax=ax, font_color="white", font_size=7, font_weight="bold")
        nx.draw_networkx_edges(bcg, pos, ax=ax, edge_color="#64748B", width=1.6)
    else:
        ax.text(0.5, 0.5, "Empty Graph", ha="center", va="center", transform=ax.transAxes)
    ax.set_title("Block-Cutpoint Graph BC(G)", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax.axis("off")

    plt.tight_layout()
    return fig
