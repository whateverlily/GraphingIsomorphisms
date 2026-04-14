from colorref import basic_colorref
from automorphismCount import problem_solve
import time

paths = ['Mod7/test/test01GI.grl', 'Mod7/test/test02GI.grl', 'Mod7/test/test03GI.grl', 'Mod7/test/test04GI.grl', 'Mod7/test/test05Aut.grl', 'Mod7/test/test06GIAut.grl', 'Mod7/test/test07GIAut.grl']


for path in paths:
    print()
    print()
    start = time.perf_counter()
    problem_solve(path)
    end = time.perf_counter()
    print(f"Execution time for {path}: {end - start:.6f} seconds")


