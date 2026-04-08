from colorref import basic_colorref
import time

start = time.perf_counter()
output = basic_colorref('/home/liliia/Documents/UT/Mod7/SampleGraphSetBranching/cubes3.grl')
end = time.perf_counter()

print(f"Execution time: {end - start:.6f} seconds")

