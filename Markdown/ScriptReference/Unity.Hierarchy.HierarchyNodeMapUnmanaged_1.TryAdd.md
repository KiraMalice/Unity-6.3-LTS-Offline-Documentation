---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.TryAdd.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.TryAdd.html"
source_sha256: 6247be17d76a2de12eef34922c009fff7110a28520e41534ab6839ba55ce5414
---

# [HierarchyNodeMapUnmanaged<T0>](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.md).TryAdd

## Declaration

```csharp
public bool TryAdd(ref Unity.Hierarchy.HierarchyNode node,
ref T value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| value | The value. |

### Returns

**bool**
`true` if the [HierarchyNode](Unity.Hierarchy.HierarchyNode.md)/value pair was added to the HierarchyNodeMapUnmanaged\_1, `false` otherwise.

### Description

Attempts to add the specified [HierarchyNode](Unity.Hierarchy.HierarchyNode.md) and value to the HierarchyNodeMapUnmanaged\_1.
