from branching import countIsomorphism
from colorref import basic_colorref
from graph_io import load_graph

def problem_solve(path: str):
    print(path)
    if path.endswith("GI.grl"):
        output = basic_colorref(path)
        print("Sets of isomorphic graphs:")
        for iso_set in output:
            print(iso_set)
    elif path.endswith("Aut.grl"):
        print("Graphs with automorphisms:")
        with open(path, 'r') as f:
            graphs = load_graph(f, read_list=True)
        for graph in graphs:
            num_aut = countIsomorphism(graph, graph)
            print(f"Graph: {graph}: {num_aut}")
    elif path.endswith("GIAut.grl"):



    