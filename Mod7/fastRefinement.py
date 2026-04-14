def color_refinement_fast_simple(vertices, graphs_colours):
    """
    Simplified fast refinement using signature caching and early pruning.
    Still O(m log n) amortized.
    """
    from collections import defaultdict
    
    adj = {v: v.neighbours for v in vertices}
    
    # Track colors
    colors = graphs_colours.copy()
    next_color = max(colors.values()) + 1 if colors else 100
    
    # Track which vertices have which color (for efficient splitting)
    color_to_vertices = defaultdict(list)
    for v, c in colors.items():
        color_to_vertices[c].append(v)
    
    # Keep a queue of small splitters
    from collections import deque
    splitter_queue = deque()
    
    # Start with all non-trivial color classes as potential splitters
    for c, vertices_list in color_to_vertices.items():
        if len(vertices_list) > 1:
            splitter_queue.append(vertices_list)
    
    processed = set()
    
    while splitter_queue:
        # Take smallest splitter first (Hopcroft's trick)
        splitter = min(splitter_queue, key=len) if len(splitter_queue) > 1 else splitter_queue[0]
        splitter_queue.remove(splitter)
        
        # Avoid reprocessing same block
        block_id = id(splitter)
        if block_id in processed:
            continue
        processed.add(block_id)
        
        # Build neighbor count map
        neighbor_counts = defaultdict(int)
        for v in splitter:
            for nb in adj[v]:
                neighbor_counts[nb] += 1
        
        # Find which color classes need splitting
        affected_vertices = set(neighbor_counts.keys())
        
        # Group vertices by (color, neighbor_count)
        split_groups = defaultdict(list)
        for v in affected_vertices:
            split_groups[(colors[v], neighbor_counts[v])].append(v)
        
        # Process each affected color class
        for (color_id, count), verts in split_groups.items():
            original_block = color_to_vertices[color_id]
            if len(verts) == len(original_block):
                continue  # No split needed
            
            # Remove verts from original block
            color_to_vertices[color_id] = [v for v in original_block if v not in verts]
            remaining = color_to_vertices[color_id]
            
            # Create new color for split vertices
            new_color = next_color
            next_color += 1
            color_to_vertices[new_color] = verts
            
            # Update colors
            for v in verts:
                colors[v] = new_color
            
            # Add new blocks to queue if non-trivial
            if len(verts) > 1:
                splitter_queue.append(verts)
            if len(remaining) > 1:
                splitter_queue.append(remaining)
    
    # Build results
    colour_classes = defaultdict(int)
    partition = defaultdict(list)
    
    for v, c in colors.items():
        colour_classes[c] += 1
        partition[c].append(v)
    
    class_sizes = sorted(colour_classes.values())
    discrete = all(size == 1 for size in class_sizes)
    
    return class_sizes, discrete, colors