import os
import glob
import sys

def solve_graph(N, edges):
    if N == 0:
        return 0
    
    # Build adjacency matrix as bitmasks for G
    adj = [0] * N
    for u, v in edges:
        adj[u] |= (1 << v)
        adj[v] |= (1 << u)
        
    # Complement adjacency for Maximum Clique (which equals MIS of G)
    comp_adj = [((1 << N) - 1) ^ adj[i] ^ (1 << i) for i in range(N)]
    
    max_clique = 0
    
    def max_clique_bb(candidates, current_size):
        nonlocal max_clique
        if current_size + candidates.bit_count() <= max_clique:
            return
        if candidates == 0:
            if current_size > max_clique:
                max_clique = current_size
            return
            
        # Pivot selection: choose u in candidates with max neighbors in candidates
        piv = candidates
        while piv:
            u = (piv & -piv).bit_length() - 1
            intersect = candidates & comp_adj[u]
            if current_size + 1 + intersect.bit_count() > max_clique:
                max_clique_bb(intersect, current_size + 1)
            candidates ^= (1 << u)
            piv ^= (1 << u)
            if current_size + candidates.bit_count() <= max_clique:
                break

    all_cand = (1 << N) - 1
    max_clique_bb(all_cand, 0)
    
    return N - max_clique

def main():
    input_files = glob.glob('/input/*.in')
    if not input_files:
        input_files = glob.glob('input/*.in')
    
    if not input_files:
        return

    os.makedirs('/output', exist_ok=True)
    
    for input_path in input_files:
        file_id = os.path.splitext(os.path.basename(input_path))[0]
        output_path = os.path.join('/output', f"{file_id}.out")
        
        with open(input_path, 'r') as f:
            lines = f.read().split()
            
        if not lines:
            continue
            
        T = int(lines[0])
        idx = 1
        results = []
        
        for _ in range(T):
            if idx >= len(lines):
                break
            N = int(lines[idx])
            M = int(lines[idx+1])
            idx += 2
            
            edges = []
            for _ in range(M):
                u = int(lines[idx])
                v = int(lines[idx+1])
                edges.append((u, v))
                idx += 2
                
            mvc_size = solve_graph(N, edges)
            results.append(str(mvc_size))
            
        with open(output_path, 'w') as out:
            out.write('\n'.join(results) + '\n')

if __name__ == '__main__':
    main()
