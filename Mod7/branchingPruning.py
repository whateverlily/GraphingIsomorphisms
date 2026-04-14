import copy
from colorref import color_refinement
from graph import Graph
from fastRefinement import color_refinement_fast_simple

def countIsomorphisms(D: list, I: list, G: Graph, H: Graph):
    #D and I are sequences of vertices of G and H respectively
    #G and H are two graphs
    #D and I define a partial isomorphism between G and H
    #return the number of isomorphisms that extend this partial isomorphism
    same = (G is H)
    if same:
        H = create_copy(G)
        #H = change_vertex_label(H)

    # #refine the colouring of the graphs
    #we colour everything uniform except for D and I which we colour the same colour
    vertices = G.vertices + H.vertices
    Dset = set(D)
    Iset = set(I)
    
    if same:
        mapping = dict(zip(D, I))
        for d, i in zip(D,I):
            if d!=i and mapping.get(i) not in (None, d):
                return 0


    graphs_colours = {}
    for v in vertices:
        graphs_colours[v] = 0

    for j, (d, i) in enumerate(zip(D, I)):
        graphs_colours[i] = 1+j
        graphs_colours[d] = 1+j

    class_sizes, discrete, graphs_colours =  color_refinement_fast_simple(vertices, graphs_colours)

    #balanced
    if not is_balanced(G, H, graphs_colours):
        return 0
    
    #defines a bijection
    if discrete:
        return 1

    #choose a colour class with C>=2
    #count each colour class
    colours = {}
    for v in G.vertices:
        if v not in Dset:
            c = graphs_colours[v]
            colours[c] = colours.get(c, 0) + 1

    chosen = None
    min_count = float('inf')
    for c, count in colours.items():
        if 1 < count < min_count:
            chosen = c
            min_count = count
    
    if chosen is None:
        return 1

    for v in G.vertices:
        if graphs_colours[v] == chosen and v not in Dset:
            x = v
            break
    
    for v in H.vertices:
        if graphs_colours[v] == chosen and v not in Iset:
            if same and x==v and x in D:
                continue
    ys = [v for v in H.vertices if graphs_colours[v] == chosen and v not in Iset and len(v.neighbours) == len(x.neighbours)]

    num = 0

    for y in ys:
        num += countIsomorphisms(D + [x], I + [y], G, H)
    return num

#Checks if the colouring of two graphs is balanced
def is_balanced(G, H, graphs_colours):
    #G and H are two graphs
    colourscountG = {}
    colourscountH = {}
    for v in G.vertices:
        c = graphs_colours[v]
        colourscountG[c] = colourscountG.get(c, 0) + 1
    for v in H.vertices:
        c = graphs_colours[v]
        colourscountH[c] = colourscountH.get(c, 0) + 1
    # Check if the colour distributions are the same
    return colourscountG == colourscountH

def exist_isomorphism(D, I, G, H):
    vertices = G.vertices + H.vertices
    Dset = set(D)
    Iset = set(I)

    graphs_colours = {v: 0 for v in vertices}
    
    for j, (d, i) in enumerate(zip(D, I)):
        graphs_colours[i] = 1+j
        graphs_colours[d] = 1+j

    class_sizes, discrete, graphs_colours =  color_refinement(vertices, graphs_colours)
    
    if not is_balanced(G, H, graphs_colours):
        return False
    
    if discrete:
        return True
    colours = {}
    for v in G.vertices:
        if v not in Dset:
            c = graphs_colours[v]
            colours[c] = colours.get(c, 0) + 1

    chosen = None
    min_count = float('inf')
    for c, count in colours.items():
        if 1 < count < min_count:
            chosen = c
            min_count = count

    if chosen is None:
        return True

    for v in G.vertices:
        if graphs_colours[v] == chosen and v not in Dset:
            x = v
            break

    ys = [
        v for v in H.vertices
        if graphs_colours[v] == chosen
        and v not in Iset
        and len(v.neighbours) == len(x.neighbours)
    ]

    for y in ys:
        if exist_isomorphism(D + [x], I + [y], G, H):
            return True

    return False

def change_vertex_label(G):
    #change labels of vertex 1 to 0
    #change labels of vertex 0 to 1
    for v in G.vertices:
        if v.label == 1:
            v.label = 0
        elif v.label == 0:
            v.label = 1
    return G


def create_copy(G):
    H = copy.deepcopy(G)
    return H

