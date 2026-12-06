"""
SmartLib AI - Unit 5: Graph Theory
Interactive Discrete Mathematics Visualizer & Library Network Engine
Institution: GM University, Davanagere | Course: Discrete Structures for Computing (UE25CS2301)
"""

from __future__ import annotations
import streamlit as st
import pandas as pd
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


def render_graph_theory_page():
    # Header
    st.markdown("""
    <div style="background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 100%); padding: 1.6rem 2rem; border-radius: 12px; margin-bottom: 1.5rem; color: white;">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
            <div>
                <span style="background: #3B82F6; color: white; padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 700; text-transform: uppercase;">Unit 5</span>
                <span style="background: rgba(255,255,255,0.2); color: white; padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; margin-left: 6px;">UE25CS2301</span>
                <h1 style="margin: 0.5rem 0 0.2rem 0; font-size: 2rem; font-weight: 800; color: white;">Graph Theory & Network Topologies</h1>
                <p style="margin: 0; opacity: 0.85; font-size: 0.95rem;">Graph representations, BFS/DFS traversal, Dijkstra shortest paths, MSTs, and Huffman coding</p>
            </div>
            <div style="text-align: right; margin-top: 0.5rem;">
                <div style="font-size: 0.8rem; opacity: 0.75;">GM University, Davanagere</div>
                <div style="font-weight: 700; color: #60A5FA;">Discrete Structures for Computing</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab_overview, tab_builder, tab_algorithms, tab_presets, tab_huffman, tab_blocks = st.tabs([
        "📖 1. Theory & Core Concepts",
        "🛠️ 2. Graph Studio & Handshaking",
        "⚡ 3. Traversals & Pathfinding",
        "🏛️ 4. Library Network Presets",
        "🗜️ 5. Huffman Coding & Compression",
        "🧩 6. Blocks & Cut-Point Graphs",
    ])

    # ==============================================================================
    # TAB 1: THEORY & CORE CONCEPTS
    # ==============================================================================
    with tab_overview:
        st.markdown("### 📚 Theoretical Framework of Graph Theory")
        st.markdown("""
    A **graph** is an ordered pair $G = (V, E)$, where $V$ is a non-empty set of **vertices** (or nodes),
    and $E$ is a set of **edges** connecting pairs of vertices. In library computing, graphs represent floor navigations,
    bibliographic citation networks, prerequisite curricula, and automated logistics.
    """)

        c1, c2 = st.columns(2)
        with c1:
            st.markdown(r"""
    #### 1. The Handshaking Lemma
    For any finite undirected graph $G = (V, E)$:
    $$\sum_{v \in V} \deg(v) = 2|E|$$

    **Key Corollary:** Every undirected graph has an **even number** of vertices with odd degree.

    For directed graphs $G = (V, E)$:
    $$\sum_{v \in V} \deg^-(v) = \sum_{v \in V} \deg^+(v) = |E|$$
    """)
            st.info("💡 **Library Analogy:** Each physical shelf aisle connects two book sections. Walking an aisle from either side counts toward both section connectivity degrees.")

        with c2:
            st.markdown(r"""
    #### 2. Key Pathfinding & Tree Algorithms
    - **Breadth-First Search (BFS):** Explores vertices layer by layer using a FIFO queue; finds shortest hop distance in unweighted graphs. Time complexity: $O(|V| + |E|)$.
    - **Depth-First Search (DFS):** Explores branch depth first using recursion/LIFO stack; identifies cycles and connectivity. Time complexity: $O(|V| + |E|)$.
    - **Dijkstra's Algorithm:** Computes single-source shortest paths on graphs with **non-negative weights** using a priority queue. Time complexity: $O((|V| + |E|) \log |V|)$.
    - **Minimum Spanning Tree (MST):** Connects all vertices with minimum total edge weight without cycles ($|V|-1$ edges).
    """)

    # ==============================================================================
    # TAB 2: GRAPH STUDIO & HANDSHAKING
    # ==============================================================================
    with tab_builder:
        st.markdown("### 🛠️ Interactive Graph Analyzer & Handshaking Lemma")
        st.caption("Construct any custom graph, verify degree counts, inspect the adjacency matrix, and validate the Handshaking Lemma.")

        col_in, col_viz = st.columns([1, 1.2])

        with col_in:
            is_directed_input = st.checkbox("Directed Graph (DiGraph)", value=False, key="studio_is_directed")
            
            default_v = "Entrance, Stacks, Reading-Hall, Circulation, Digital-Lab"
            v_input = st.text_input("Vertices (comma-separated):", value=default_v, key="studio_v")
            
            default_e = (
                "Entrance -- Stacks: 4\n"
                "Entrance -- Circulation: 2\n"
                "Stacks -- Circulation: 1\n"
                "Circulation -- Reading-Hall: 5\n"
                "Stacks -- Reading-Hall: 8\n"
                "Reading-Hall -- Digital-Lab: 3"
            )
            e_input = st.text_area(
                "Edges (Format: `u -- v: weight`, `u -> v: weight`, or `u - v` per line):",
                value=default_e,
                height=150,
                key="studio_e",
            )

            parse_btn = st.button("Analyze Graph", type="primary", key="btn_parse_graph")

        # Parsing logic
        vertices_list = [v.strip() for v in v_input.split(",") if v.strip()]
        node_set = set(vertices_list)
        parsed_edges = []
        error_msg = None

        for line in e_input.strip().split("\n"):
            line = line.strip()
            if not line:
                continue
            try:
                edge_tuple = parse_edge_input(line, valid_nodes=node_set)
                parsed_edges.append(edge_tuple)
            except Exception as e:
                error_msg = f"Failed to parse edge line: '{line}'. {str(e)}"
                break

        if error_msg:
            st.error(error_msg)
        else:
            try:
                res = create_and_analyze_graph(vertices_list, parsed_edges, is_directed=is_directed_input)

                with col_viz:
                    fig = draw_library_graph(res["graph"], title="Interactive Graph Visualization")
                    st.pyplot(fig)

                st.markdown("---")
                m1, m2, m3, m4, m5 = st.columns(5)
                m1.metric("Vertices |V|", res["num_vertices"])
                m2.metric("Edges |E|", res["num_edges"])
                m3.metric("Connected", "Yes" if res["is_connected"] else "No")
                m4.metric("Components", res["num_components"])
                m5.metric("Handshaking Verified", "✅ TRUE" if res["handshaking_valid"] else "❌ FALSE")

                c_deg, c_mat = st.columns(2)
                with c_deg:
                    st.markdown("#### 🔢 Handshaking Lemma Verification")
                    st.latex(res["handshaking_text"])
                    st.markdown(f"**Degree Sequence:** `{res['degree_sequence']}`")
                    
                    if res["bridges"]:
                        st.warning(f"⚠️ **Bridges (Critical Bottlenecks):** {res['bridges']}")
                    if res["articulation_points"]:
                        st.warning(f"⚠️ **Articulation Points (Cut Vertices):** {res['articulation_points']}")

                with c_mat:
                    st.markdown("#### 🔲 Adjacency Matrix $A$")
                    st.dataframe(res["df_adjacency"], width="stretch")

            except Exception as ex:
                st.error(f"Graph Construction Error: {ex}")

    # ==============================================================================
    # TAB 3: TRAVERSALS & PATHFINDING
    # ==============================================================================
    with tab_algorithms:
        st.markdown("### ⚡ Graph Traversal & Shortest Path Algorithms")
        st.caption("Execute BFS, DFS, Dijkstra's Shortest Path, and Minimum Spanning Tree (MST).")

        if 'res' in locals() and not error_msg:
            curr_g = res["graph"]
            all_nodes = res["vertices"]
            
            algo_choice = st.radio(
                "Select Algorithm:",
                ["Dijkstra's Shortest Path", "Breadth-First Search (BFS)", "Depth-First Search (DFS)", "Minimum Spanning Tree (MST)"],
                horizontal=True,
            )

            if algo_choice == "Dijkstra's Shortest Path":
                col_s, col_t = st.columns(2)
                with col_s:
                    src = st.selectbox("Source Vertex:", all_nodes, index=0, key="dijk_src")
                with col_t:
                    dst = st.selectbox("Destination Vertex:", all_nodes, index=min(len(all_nodes)-1, 3), key="dijk_dst")

                try:
                    dijk_res = run_dijkstra_shortest_path(curr_g, src, dst)
                    if dijk_res["is_reachable"]:
                        st.success(f"🎯 **Shortest Path:** {' ➔ '.join(dijk_res['path'])} | **Total Cost/Distance:** {dijk_res['total_distance']}")
                        fig_d = draw_library_graph(
                            curr_g,
                            highlight_nodes=dijk_res["path"],
                            highlight_edges=dijk_res["path_edges"],
                            title=f"Dijkstra Shortest Path: {src} ➔ {dst} (Cost: {dijk_res['total_distance']})",
                        )
                        st.pyplot(fig_d)
                    else:
                        st.error(f"❌ Destination '{dst}' is not reachable from '{src}'.")
                except Exception as e:
                    st.error(f"Algorithm Error: {e}")

            elif algo_choice == "Breadth-First Search (BFS)":
                src = st.selectbox("Start Node for BFS:", all_nodes, index=0, key="bfs_src")
                bfs_res = run_bfs(curr_g, src)
                st.info(f"🧭 **BFS Traversal Order (FIFO Queue):** {' ➔ '.join(bfs_res['traversal_order'])}")
                fig_bfs = draw_library_graph(
                    curr_g,
                    highlight_nodes=bfs_res["traversal_order"],
                    highlight_edges=bfs_res["tree_edges"],
                    title=f"BFS Exploration Tree from {src}",
                )
                st.pyplot(fig_bfs)

            elif algo_choice == "Depth-First Search (DFS)":
                src = st.selectbox("Start Node for DFS:", all_nodes, index=0, key="dfs_src")
                dfs_res = run_dfs(curr_g, src)
                st.info(f"🌲 **DFS Traversal Order (Recursive LIFO):** {' ➔ '.join(dfs_res['traversal_order'])}")
                fig_dfs = draw_library_graph(
                    curr_g,
                    highlight_nodes=dfs_res["traversal_order"],
                    highlight_edges=dfs_res["tree_edges"],
                    title=f"DFS Exploration Tree from {src}",
                )
                st.pyplot(fig_dfs)

            elif algo_choice == "Minimum Spanning Tree (MST)":
                if curr_g.is_directed():
                    st.warning("⚠️ Minimum Spanning Tree is defined for undirected connected graphs. Toggle off 'Directed' in the Studio tab.")
                elif not res["is_connected"]:
                    st.warning("⚠️ Graph is disconnected. An MST requires a fully connected graph.")
                else:
                    mst_res = compute_minimum_spanning_tree(curr_g)
                    st.success(f"🌳 **Minimum Spanning Tree Total Weight:** {mst_res['total_weight']} across {mst_res['num_edges']} edges.")
                    mst_edges_pairs = [(u, v) for u, v, _ in mst_res["mst_edges"]]
                    fig_mst = draw_library_graph(
                        curr_g,
                        highlight_edges=mst_edges_pairs,
                        title=f"Minimum Spanning Tree (Weight = {mst_res['total_weight']})",
                    )
                    st.pyplot(fig_mst)

    # ==============================================================================
    # TAB 4: LIBRARY NETWORK PRESETS
    # ==============================================================================
    with tab_presets:
        st.markdown("### 🏛️ Real-World Library Topology Scenarios")
        st.caption("Standardized discrete graph representations modeled after university library infrastructure.")

        presets = get_library_graph_presets()
        selected_preset_name = st.selectbox("Select Scenario:", list(presets.keys()))
        preset_data = presets[selected_preset_name]

        st.markdown(f"**Scenario Description:** {preset_data['description']}")

        preset_analysis = create_and_analyze_graph(
            preset_data["vertices"],
            preset_data["edges"],
            preset_data["is_directed"],
        )

        cp1, cp2 = st.columns([1.2, 1])
        with cp1:
            fig_preset = draw_library_graph(preset_analysis["graph"], title=selected_preset_name)
            st.pyplot(fig_preset)

        with cp2:
            st.markdown("#### Scenario Metrics")
            st.write(f"- **Network Type:** {'Directed (DAG)' if preset_data['is_directed'] else 'Undirected Weighted'}")
            st.write(f"- **Total Nodes:** {preset_analysis['num_vertices']}")
            st.write(f"- **Total Connections (Edges):** {preset_analysis['num_edges']}")
            st.write(f"- **Connected:** {preset_analysis['is_connected']}")
            
            st.markdown("#### Quick Shortest Route Solver")
            s_node = st.selectbox("From:", preset_analysis["vertices"], index=0, key="pre_from")
            e_node = st.selectbox("To:", preset_analysis["vertices"], index=len(preset_analysis["vertices"])-1, key="pre_to")

            if st.button("Find Route", key="btn_pre_route"):
                route = run_dijkstra_shortest_path(preset_analysis["graph"], s_node, e_node)
                if route["is_reachable"]:
                    st.success(f"🏁 Route: {' ➔ '.join(route['path'])} (Distance/Time: {route['total_distance']})")
                else:
                    st.error("No valid path exists between selected nodes.")

    # ==============================================================================
    # TAB 5: HUFFMAN CODING & COMPRESSION
    # ==============================================================================
    with tab_huffman:
        st.markdown("### 🗜️ Information Theory & Huffman Coding Studio")
        st.caption("Construct prefix-free Huffman trees, encode text messages into optimal variable-length codes, and calculate lossless compression ratios.")

        sample_text = st.text_input(
            "Message to Encode:",
            value="DISCRETE STRUCTURES SMARTLIB GM UNIVERSITY",
            help="Type any text to observe dynamic frequency tree construction.",
        )

        if sample_text.strip():
            try:
                huff = generate_huffman_coding(sample_text)

                hc1, hc2, hc3, hc4 = st.columns(4)
                hc1.metric("Original Characters", huff["total_characters"])
                hc2.metric("Fixed ASCII/Uniform Bits", f"{huff['total_fixed_bits']} bits")
                hc3.metric("Huffman Encoded Bits", f"{huff['total_huffman_bits']} bits")
                hc4.metric("Bandwidth Savings", f"{huff['compression_ratio_percent']}%", delta=f"{huff['compression_ratio_percent']}%")

                st.markdown("---")
                c_freq, c_code = st.columns([1, 1.2])

                with c_freq:
                    st.markdown("#### 📊 Character Frequencies & Codewords")
                    df_codes = pd.DataFrame([
                        {
                            "Character": repr(ch) if ch == " " else ch,
                            "Frequency": huff["frequencies"][ch],
                            "Codeword": huff["codewords"][ch],
                            "Bit Length": len(huff["codewords"][ch]),
                        }
                        for ch in sorted(huff["frequencies"].keys())
                    ])
                    st.dataframe(df_codes, width="stretch")

                with c_code:
                    st.markdown("#### ⚡ Encoded Bitstream & Verification")
                    st.text_area("Binary Bitstream:", value=huff["encoded_bits"], height=100)
                    
                    st.markdown(f"**Decoded Verification (Lossless):** `{huff['decoded_text']}`")
                    if huff["decoded_text"] == sample_text:
                        st.success("✅ Lossless Reconstruction Verified: Decoded text matches original input 100%.")

                    st.markdown(r"""
    #### 📐 Prefix-Free Mathematical Property
    In a prefix-free code, **no valid codeword is a prefix of any other codeword**.
    This guarantees unique, instantaneous decodability without requiring delimiter characters.
    """)

            except Exception as ex:
                st.error(f"Huffman Error: {ex}")
        else:
            st.warning("Please enter text to generate Huffman codes.")

    # ==============================================================================
    # TAB 6: BLOCKS, BLOCK GRAPHS & CUT-POINT GRAPHS
    # ==============================================================================
    with tab_blocks:
        st.markdown("### 🧩 Blocks (Biconnected Components), Block Graphs & Cut-Point Graphs")
        st.caption("Decompose the current undirected Graph Studio topology into maximal biconnected blocks, block graph B(G), cut-point graph C(G), and block-cutpoint tree BC(G).")

        if "res" in locals() and not error_msg:
            if res["is_directed"]:
                st.warning("⚠️ Blocks and cut-point graphs require an undirected graph. Uncheck 'Directed Graph (DiGraph)' in Tab 2.")
            else:
                bc_res = analyze_blocks_and_cutpoints(res["graph"])

                bm1, bm2, bm3, bm4 = st.columns(4)
                bm1.metric("Blocks |B|", bc_res["num_blocks"])
                bm2.metric("Cut-Points (Articulation)", bc_res["num_cut_points"])
                bm3.metric("Block Graph Edges", bc_res["block_graph"].number_of_edges())
                bm4.metric("Cut-Point Graph Edges", bc_res["cutpoint_graph"].number_of_edges())

                df_blocks = pd.DataFrame([
                    {
                        "Block": b["name"],
                        "Vertices": ", ".join(b["vertices"]),
                        "Edges": ", ".join(f"({u}, {v})" for u, v in b["edges"]) or "None (Isolated)",
                        "Bridge Block (K2)": "Yes" if b["is_bridge_block"] else "No",
                        "Cut-Points in Block": ", ".join(b["cutpoints"]) or "None",
                    }
                    for b in bc_res["blocks"]
                ])
                st.dataframe(df_blocks, hide_index=True, width="stretch")

                fig_bc = draw_blocks_and_cutpoint_graphs(bc_res)
                st.pyplot(fig_bc)
        else:
            st.info("Fix graph edge input errors in Tab 2 to inspect blocks and cut-point graphs.")


if __name__ == "__main__":
    render_graph_theory_page()
