# Extracted from chapters/13/chapter13.tex:383-409
# Label: lst:ch12-connected-components-union-find
# Caption: Connected components with union-find

def connected_components(edges: pd.DataFrame, a: str, b: str) -> pd.Series:
    """Component id per node. Large components are usually a defect.

    In entity resolution, a component spanning thousands of records
    means an over-permissive matching rule has chained unrelated
    entities together through a shared attribute like a shared phone
    number or a placeholder address.
    """
    parent: dict = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]      # path compression
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[rx] = ry

    for x, y in zip(edges[a], edges[b]):
        union(x, y)
    return pd.Series({node: find(node) for node in parent}, name="component")
