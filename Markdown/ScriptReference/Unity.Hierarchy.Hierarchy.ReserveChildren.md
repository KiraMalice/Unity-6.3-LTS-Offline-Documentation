---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.Hierarchy.ReserveChildren.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.Hierarchy.ReserveChildren.html"
source_sha256: 216d87ea929a4b269aebf45b08cf09e18e987c4b026cc42188b0a5cb1322170a
---

# [Hierarchy](Unity.Hierarchy.Hierarchy.md).ReserveChildren

## Declaration

```csharp
public void ReserveChildren(ref Unity.Hierarchy.HierarchyNode node,
int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| count | The number of children nodes to reserve memory for. |

### Description

Ensures that the hierarchy node has enough memory reserved for storing the specified number of children nodes.
