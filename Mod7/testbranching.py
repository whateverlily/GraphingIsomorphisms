from branching import countIsomorphism, exist_isomorphism
from colorref import basic_colorref
from graph_io import load_graph

path = "Mod7/SampleGraphSetBranching/cubes6.grl"

with open(path, 'r') as f:
    graphs = load_graph(f, read_list=True)

#first put into basic_colorref to get equivalence classes and then we can test countIsomorphism on the graphs in the same equivalence class

output = basic_colorref(path)

#arrays of tuples - group indices + count of automorphisms for the group - only appended once
count = [()]

#print (output)

G = graphs[2]
H = graphs[3]
D = []
I = []


#print(countIsomorphism(D, I, G, H))
print(exist_isomorphism(D, I, G, H))