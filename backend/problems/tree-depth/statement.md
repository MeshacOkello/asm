A binary tree's nodes are numbered from 0, and two arrays hold its shape: `left[i]` and `right[i]` are the numbers of node `i`'s children, or -1 where a child is missing. Write the function `treeDepth`, which returns the depth of the subtree whose root is `node`: the number of nodes on its longest path from `node` down to a leaf. Recursively, an empty tree (`node` is -1) has depth 0, and any other has depth 1 + the larger of its two subtrees' depths.

```c
long treeDepth(const long *left, const long *right, long node);
```

The arguments arrive as the calling convention places them: `left` in `x0`, `right` in `x1` and `node` in `x2`. The tree has between 1 and 40 nodes, and `left` and `right` have one element per node. `node` is -1 or the number of a node. A tree can be a single chain of 40 nodes, so the recursion can nest 40 calls deep: keep each frame small. Return the result in `x0`.

## Examples

```
treeDepth([1, 3, -1, -1], [2, -1, -1, -1], 0)  returns 3
treeDepth([-1], [-1], 0)                       returns 1
treeDepth([-1, -1], [1, -1], -1)               returns 0
treeDepth([-1, -1, -1], [1, 2, -1], 0)         returns 3
treeDepth([1, 3, -1, -1], [2, -1, -1, -1], 1)  returns 2
```
