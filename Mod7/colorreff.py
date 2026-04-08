from graph_io import load_graph, read_graph_list, write_dot
from graph import Graph

def basic_colorref(path):
    GLOBAL_COLOUR_MAP = {}
    NEXT_GLOBAL_COLOUR = 0

    with open(path, 'r') as f:
        graphs = load_graph(f, read_list=True)
    #get graphs
    # graphs = get_graphs(path)

    result = []
    Is = {}

    #iterate through refining colouring
    for i, graph in enumerate(graphs):
        #refine colouring
        class_sizes, signatures, GLOBAL_COLOUR_MAP, NEXT_GLOBAL_COLOUR = colour_ref(graph, GLOBAL_COLOUR_MAP, NEXT_GLOBAL_COLOUR)
        Is[i] = graphs[i]
        result.append((i, tuple(class_sizes), signatures))
    
    group = {}

    num = {}

    #we only output based on the equivalence classes
    for i, class_sizes, signatures in result:
        key = (class_sizes, tuple(sorted(signatures.values())))

        if key not in group:
            group[key] = []

        group[key].append(signatures)

        if len(group[key]) == 2:
            num[key] = countIsomorphism(0, 0, graphs[group[key][0]], graphs[group[key][1]])
    

    output = []

    #we group them based on the equivalence classes and then we output the groups but no final colours
    for (class_sizes, signatures), indices in group.items():
        #output.append((sorted(indices), list(class_sizes), iterations, discrete))
        output.append((sorted(indices)))

    #put into appropriate format
    #sorted list of indices of graphs in equivalence classes
    #list of colours
    #num of iterations for stabilisation
    #is it discrete or no

    output.sort(key=lambda x: x[0])
    #return the groups
    return output


def colour_ref(graph, GLOBAL_COLOUR_MAP, NEXT_GLOBAL_COLOUR):
    #Refinement 0: unifrom colouring
    colouring = {v: 0 for v in graph.vertices}
    #counts iterations
    iteration = 0
    signatures = {v: 0 for v in graph.vertices}

    #uniform colouring 
    #colour based on num of neighbours
    #change colours based on the colours of the neighbours

    #Refinement 1 thru whatever
    while True:
        new_colouring = {}

        for v in graph.vertices:
            #signature
            #get the colours of the neighbours
            neighbour_colours = sorted([colouring[neighbour] for neighbour in v.neighbours])

            #signature is the colour of the vertex and the multiset of neighbour colours
            signature = (colouring[v], tuple(neighbour_colours))
            signatures[v] = signature

            if signature not in GLOBAL_COLOUR_MAP:
                GLOBAL_COLOUR_MAP[signature] = NEXT_GLOBAL_COLOUR
                NEXT_GLOBAL_COLOUR += 1

            new_colouring[v] = GLOBAL_COLOUR_MAP[signature]
            v.color = new_colouring[v]

        #check if colouring stabilised -> if the number of colours did not change, then we are done
        if len(set(new_colouring.values())) == len(set(colouring.values())):
            break

        colouring = new_colouring
        iteration += 1

    #get the sizes of the colour classes
    colour_classes = {}

    for v in colouring:
        c = colouring[v]
        colour_classes[c] = colour_classes.get(c, 0) + 1

    #final partition of the graph based on the colour classes so we can group later for the equivalence classes    
    partition = {}
    for v, c in colouring.items():
        partition.setdefault(c, []).append(v)

    #class sizes sorted
    classs_sizes = sorted(colour_classes.values())

    #check if discrete
    discrete = all(size == 1 for size in classs_sizes)

    #refine the colouring of the graphs
    #return the refined graphs
    return signatures, GLOBAL_COLOUR_MAP, NEXT_GLOBAL_COLOUR


def countIsomorphism(D, I, G, H, GLOBAL_COLOUR_MAP, NEXT_GLOBAL_COLOUR):
    #D + I equal length sequences of vertices of G resp H

    #compute coarest stable coulouring
    D, GLOBAL_COLOUR_MAP, NEXT_GLOBAL_COLOUR = colour_ref(G, GLOBAL_COLOUR_MAP, NEXT_GLOBAL_COLOUR)
    I, GLOBAL_COLOUR_MAP, NEXT_GLOBAL_COLOUR = colour_ref(H, GLOBAL_COLOUR_MAP, NEXT_GLOBAL_COLOUR)

    #if B is unbalanced -> return 0
    if not is_balanced(D, I):
        return 0
    
    #If B defines a bijectiong -> return 1
    if is_bijective(D, I):
        return 1

    #1) Choose a colour class with C>=2
   
    
    #2) choose x that is in the colour class
    

    num = 0

    for y in :
        num += countIsomorphism(D + [x], I + [y], G, H)
    return num

def is_bijective(D, I):
    #check if D and I define a bijection
    #D and I are sequences of vertices of G and H respectively
    if len(D) != len(I):
        return False
    
    for i in I:
        for d in D:
    
    return True

def is_balanced(G, H):
    # Implementation for checking if a graph coluring is balanced
    #G and H are two graphs
    #D and I are sequences of vertices of these two graphs
    countG = {}
    countH = {}

    for v in G:
        c = v
        countG[c] = countG.get(c, 0) + 1
    for v in H:
        c = v
        countH[c] = countH.get(c, 0) + 1

    # Check if the colour distributions are the same
    return countG == countH

def branching(path):
    GLOBAL_COLOUR_MAP = {}
    NEXT_GLOBAL_COLOUR = 0

    with open(path, 'r') as f:
        graphs = load_graph(f, read_list=True)
    #get graphs
    # graphs = get_graphs(path)

    result = []
    Is = {}

    for i, graph in enumerate(graphs):
