---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetIndicesWithAnyFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetIndicesWithAnyFlags.html"
source_sha256: 2a701dcbd0fe318b652c05568120087c0af9f43c54d237d9ba74d1b0f61deb8a
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).GetIndicesWithAnyFlags

## Declaration

```csharp
public int GetIndicesWithAnyFlags(Unity.Hierarchy.HierarchyNodeFlags flags,
Span<int> outIndices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |
| outIndices | The hierarchy node indices. |

### Returns

**int**
The number of indices written in the span.

### Description

Gets the indices for all hierarchy nodes that have any of the specified flags set.

---

## Declaration

```csharp
public int[] GetIndicesWithAnyFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Returns

**int[]**
The hierarchy node indices.

### Description

Gets the indices for all hierarchy nodes that have any of the specified flags set.
