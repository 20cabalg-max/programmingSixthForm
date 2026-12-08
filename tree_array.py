tree = [
    [1, 24, 3],
    [5, 15, 2],
    [-1, 17, -1],
    [4, 38, 6],
    [-1,29,-1],
    [-1,9,-1],
    [-1,58,-1]
]

def in_order(p):


def post_order(p):


def pre_order(p):
    print(tree[p][1] != -1)
    if tree[p][0] != -1:
        pre_order(tree[p][0])
    if tree[p][2] != -1:
        
