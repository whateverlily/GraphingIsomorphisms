from branching import countIsomorphism, exist_isomorphism
from graph_io import load_graph


def problem_solve(path: str):
    print(path)

    with open(path, 'r') as f:
        graphs = load_graph(f, read_list=True)

    # ---------------- GI ----------------
    if path.endswith("GI.grl"):
        print("GI.grl")
        classes = gI(graphs)
        for c in classes:
            print(c)

    # ---------------- AUT ----------------
    elif path.endswith("Aut.grl") and not path.endswith("GIAut.grl"):
        aUT(graphs)

    # ---------------- GI + AUT ----------------
    elif path.endswith("GIAut.grl"):
        gIAUT(graphs)

def gIAUT(graphs):
    print("Sets of isomorphic graphs and automorphisms:")

    classes = gI(graphs)

    for c in classes:
        if len(c) == 1:
            print(c, ": ", countIsomorphism([], [], graphs[c[0]], graphs[c[0]]))
        else:
            print(c, ": ", countIsomorphism([], [], graphs[c[0]], graphs[c[1]]))

def aUT(graphs):
    print("Graphs with automorphisms:")

    for i, G in enumerate(graphs):
        num_aut = countIsomorphism([], [], G, G)
        print(f"{i}: {num_aut}")

    
def gI(graphs):
    print("Sets of isomorphic graphs:")

    classes = []

    for i, G in enumerate(graphs):
        placed = False

        for iso_class in classes:
            rep = iso_class[0]


            if exist_isomorphism([], [], G, graphs[rep]):
                iso_class.append(i)
                placed = True
                break

        if not placed:
            classes.append([i])

    return classes
