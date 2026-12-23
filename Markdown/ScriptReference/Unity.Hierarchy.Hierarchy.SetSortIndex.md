---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.Hierarchy.SetSortIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.Hierarchy.SetSortIndex.html"
source_sha256: 5280d4035f4b557a27eefca9d97e60fb3fb6f319acd7449812af4f59afcddd7f
---

# [Hierarchy](Unity.Hierarchy.Hierarchy.md).SetSortIndex

## Declaration

```csharp
public void SetSortIndex(ref Unity.Hierarchy.HierarchyNode node,
int sortIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| sortIndex | The sort index. |

### Description

Sets the sort index of a hierarchy node.

After setting sort indexes, you must call SortChildren or SortChildrenRecursive on the parent node to sort the child nodes.
