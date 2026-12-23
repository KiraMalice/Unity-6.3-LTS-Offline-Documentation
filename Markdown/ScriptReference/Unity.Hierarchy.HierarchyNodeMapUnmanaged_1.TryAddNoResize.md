---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.TryAddNoResize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.TryAddNoResize.html"
source_sha256: e21f2797adf960009d265175dc58e2e930dec2f3c2c74ba141516a57d782ffa3
---

# [HierarchyNodeMapUnmanaged<T0>](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.md).TryAddNoResize

## Declaration

```csharp
public bool TryAddNoResize(ref Unity.Hierarchy.HierarchyNode node,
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

Attempts to add the specified [HierarchyNode](Unity.Hierarchy.HierarchyNode.md) and value to the HierarchyNodeMapUnmanaged\_1 without increasing capacity.
