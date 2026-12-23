---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.TryGetValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.TryGetValue.html"
source_sha256: 9c7f9cd9a2ad3188a161471212be8a1f6af93689a7735b047d2298b999b60379
---

# [HierarchyNodeMapUnmanaged<T0>](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.md).TryGetValue

## Declaration

```csharp
public bool TryGetValue(ref Unity.Hierarchy.HierarchyNode node,
out T value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| value | The value. |

### Returns

**bool**
`true` if the HierarchyNodeMapUnmanaged\_1 contains the specified [HierarchyNode](Unity.Hierarchy.HierarchyNode.md), `false` otherwise.

### Description

Gets the value associated with the specified [HierarchyNode](Unity.Hierarchy.HierarchyNode.md).
