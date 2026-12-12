
import math
import geopandas as gpd
import networkx as nx
from libpysal.graph import Graph

K = 4            # number of territories
LAMBDA = 0.25    # weight of the compactness penalty; 0 = balance only

gdf = gpd.read_file("zcta.geojson").to_crs(5070)  # CONUS Albers: equal-area, metres
gdf = gdf.set_index("ZCTA5").sort_index()
pop = gdf["POP100"].astype(int).to_dict()

# Queen contiguity: ZCTAs that share any boundary point are neighbours.
g = Graph.build_contiguity(gdf, rook=False)
G = nx.Graph()
G.add_nodes_from(gdf.index)
G.add_edges_from((a, b) for a, b in g.adjacency.index if a != b)
assert nx.is_connected(G), "split islands into their own problem first"

target = sum(pop.values()) / K


def seeds(k):
    # Farthest-point seeding on centroids spreads the seeds across the study area.
    c = gdf.geometry.centroid
    chosen = [max(pop, key=pop.get)]
    while len(chosen) < k:
        chosen.append(max(gdf.index, key=lambda z: min(c[z].distance(c[s]) for s in chosen)))
    return chosen


def grow(seed_list):
    # Region growing: the lightest territory claims its best-connected unassigned neighbour.
    assign = {s: i for i, s in enumerate(seed_list)}
    load = [pop[s] for s in seed_list]
    while len(assign) < len(G):
        for t in sorted(range(K), key=lambda t: load[t]):
            frontier = {n for z, tt in assign.items() if tt == t for n in G[z] if n not in assign}
            if frontier:
                pick = max(frontier, key=lambda n: (sum(assign.get(m) == t for m in G[n]), -pop[n]))
                assign[pick] = t
                load[t] += pop[pick]
                break
        else:
            raise RuntimeError("unreachable ZCTAs")
    return assign


def loads(assign):
    out = [0] * K
    for z, t in assign.items():
        out[t] += pop[z]
    return out


def deviation(assign):
    return max(abs(l - target) for l in loads(assign)) / target


def polsby_popper(assign, t):
    shape = gdf.loc[[z for z, tt in assign.items() if tt == t]].geometry.union_all()
    return 4 * math.pi * shape.area / shape.length ** 2


def cost(assign):
    worst_shape = min(polsby_popper(assign, t) for t in range(K))
    return deviation(assign) + LAMBDA * (1 - worst_shape)


def contiguous_without(assign, z):
    rest = [n for n, t in assign.items() if t == assign[z] and n != z]
    return bool(rest) and nx.is_connected(G.subgraph(rest))


def swap(assign, max_rounds=500):
    # Local search: move one boundary ZCTA to a neighbouring territory when that lowers
    # the cost and leaves its old territory contiguous. Stop when no move helps.
    for _ in range(max_rounds):
        best, move = cost(assign), None
        for z, t in assign.items():
            for u in {assign[n] for n in G[z]} - {t}:
                if not contiguous_without(assign, z):
                    continue
                assign[z] = u
                c = cost(assign)
                assign[z] = t
                if c < best:
                    best, move = c, (z, u)
        if not move:
            return assign
        assign[move[0]] = move[1]
    return assign


def report(label, assign):
    l = loads(assign)
    print(f"{label}: loads={l} max/min={max(l) / min(l):.3f} worst dev={deviation(assign):.1%} "
          f"pp={[round(polsby_popper(assign, t), 2) for t in range(K)]}")


assign = grow(seeds(K))
report("grown  ", assign)
assign = swap(assign)
report("swapped", assign)
