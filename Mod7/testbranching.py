from branching import countIsomorphism
from colorref import basic_colorref
from graph_io import load_graph

path = "/home/liliia/Documents/UT/Mod7/SampleGraphSetBranching/cubes9.grl"

with open(path, 'r') as f:
    graphs = load_graph(f, read_list=True)

#first put into basic_colorref to get equivalence classes and then we can test countIsomorphism on the graphs in the same equivalence class

output = basic_colorref(path)

#arrays of tuples - group indices + count of automorphisms for the group - only appended once
count = [()]

print (output)
for group in output:
    if group[0][0] > 1:
        #print(group, ": ", countIsomorphism([], [], graphs[group[0]], graphs[group[1]]))
        for i in range(len(group[0])):
            for j in range(i+1, len(group[0])):
                count = countIsomorphism([], [], graphs[group[0][i]], graphs[group[0][j]])
                if count > 0:
                    output.append((group[0][i], group[0][j], count))
        #print(group)
    elif(len(group[0]) == 1):
        print(group, ": ", countIsomorphism([], [], graphs[group[0][0]], graphs[group[0][0]]))


G = graphs[0]
H = graphs[1]
D = []
I = []


print(countIsomorphism(D, I, G, H))