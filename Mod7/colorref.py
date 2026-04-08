from graph_io import load_graph, read_graph_list, write_dot
from graph import Graph
"""
[Vertex1] [Vertex2]
[Colour1] [Colour2]
"""

#graphs is a 2d array of graphs vertices and the colours of them
def color_refinement(vertices, graphs_colours):

    #im gonna reserve the first 100 colours for the pretty colours
    #Refinement 0: unifrom colouring -> assume the initial colouring already done

    #Refinement 1 thru whatever
    while True:
        next_colour = 101
        signatures = {}
        new_colouring = {}

        for v in vertices:
            #signature
            #get the colours of the neighbours
            neighbour_colours = sorted(graphs_colours[neighbour] for neighbour in v.neighbours)

            #signature is the colour of the vertex and the multiset of neighbour colours
            signature = (graphs_colours[v], tuple(neighbour_colours))

            #assign new colour based on signature
            if signature not in signatures:
                signatures[signature] = next_colour
                next_colour += 1

            new_colouring[v] = signatures[signature]

        #check if colouring stabilised
        if new_colouring == graphs_colours:
            break

        graphs_colours = new_colouring

    #get the sizes of the colour classes
    colour_classes = {}

    for v in graphs_colours:
        c = graphs_colours[v]
        colour_classes[c] = colour_classes.get(c, 0) + 1

    #final partition of the graph based on the colour classes so we can group later for the equivalence classes    
    partition = {}
    for v, c in graphs_colours.items():
        partition.setdefault(c, []).append(v)

    #final partition of the graph based on the colour classes so we can group later for the equivalence classes

    #class sizes sorted
    classs_sizes = sorted(colour_classes.values())

    #check if discrete
    discrete = all(size == 1 for size in classs_sizes)
    #refine the colouring of the graphs
    #return the refined graphs

    return classs_sizes, discrete, graphs_colours


def basic_colorref(path):
    GLOBAL_COLOUR_MAP = {}
    NEXT_GLOBAL_COLOUR = 0

    with open(path, 'r') as f:
        graphs = load_graph(f, read_list=True)
    #get graphs
    # graphs = get_graphs(path)
    result = []
    #iterate through refining colouring
    for i, graph in enumerate(graphs):
        #refine colouring
        class_sizes, iteration, discrete, final_colours, GLOBAL_COLOUR_MAP, NEXT_GLOBAL_COLOUR = colour_refinement(i, graph, GLOBAL_COLOUR_MAP, NEXT_GLOBAL_COLOUR)
        result.append((i, tuple(class_sizes), iteration, discrete, final_colours))
    
    group = {}

    #we only output based on the equivalence classes
    for i, class_sizes, iteration, discrete, final_colours in result:
        #print('color of graph ', i, ' ', final_colours)
        key = (class_sizes, iteration, discrete, tuple(sorted(final_colours.values())))
        if key not in group:
            group[key] = []
        group[key].append(i)
    
    output = []

    #we group them based on the equivalence classes and then we output the groups but no final colours
    for (class_sizes, iterations, discrete, final_colours), indices in group.items():
        output.append((sorted(indices), list(class_sizes), iterations, discrete))

    #put into appropriate format
    #sorted list of indices of graphs in equivalence classes
    #list of colours
    #num of iterations for stabilisation
    #is it discrete or no

    output.sort(key=lambda x: x[0])
    #return the groups
    return output




def get_graphs(path):
    #get graphs from path
    graphs = []
    graph = None
    reading = False
    with open(path, 'r') as f:
        for line in f:

            line = line.strip()

            if not line:
                continue

            #Starts new graph
            if line.startswith('---'):
                if graph is not None:
                    graphs.append(graph)
                graph = None
                reading = False
                continue

            #EITTHER num of vertices or edges
            if line == '# Number of vertices:':
                reading = False
                continue

            #get number of vertices
            if line.isdigit():
                num_vertices = int(line)
                graph = {i: set() for i in range(num_vertices)}
                continue

            #start reading edges
            if line.startswith('# Edge list:'):
                reading = True
                continue
                
            #read the edges
            if reading:
                u, v = map(int, line.split(','))
                graph[u].add(v)
                graph[v].add(u)
                #stop reading edges
            
        #last graph
        if graph is not None:
            graphs.append(graph)

    return graphs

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
    return classs_sizes, signatures, GLOBAL_COLOUR_MAP, NEXT_GLOBAL_COLOUR


def colour_refinement(i, graph, GLOBAL_COLOUR_MAP, NEXT_GLOBAL_COLOUR):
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
    return classs_sizes, iteration, discrete, signatures, GLOBAL_COLOUR_MAP, NEXT_GLOBAL_COLOUR