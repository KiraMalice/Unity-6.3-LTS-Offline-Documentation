---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyCommandList.SortChildren.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyCommandList.SortChildren.html"
source_sha256: 1bdc3eba043d2386b5fd4f53a1a3b83d6dbf97cb7b4b42fde9ee8533695ca453
---

# [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList.md).SortChildren

## Declaration

```csharp
public bool SortChildren(ref Unity.Hierarchy.HierarchyNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node with child nodes to sort by their index. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Sorts the child nodes of a hierarchy node by their sort index.

---

## Declaration

```csharp
Obsolete 


public bool SortChildren(ref Unity.Hierarchy.HierarchyNode node,
bool recurse);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node with child nodes to sort by their index. |
| recurse | Whether to sort the child nodes recursively. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Sorts the child nodes of a hierarchy node by their sort index.
