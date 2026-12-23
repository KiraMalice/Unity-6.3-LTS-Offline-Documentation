---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetIndicesWithAllFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetIndicesWithAllFlags.html"
source_sha256: b8c45e3f5ce5a0b59e35426d328b4d4c3c2d28e5c28fdf4fae154a6a025a3590
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).GetIndicesWithAllFlags

## Declaration

```csharp
public int GetIndicesWithAllFlags(Unity.Hierarchy.HierarchyNodeFlags flags,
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

Gets the indices for all hierarchy nodes that have all of the specified flags set.

---

## Declaration

```csharp
public int[] GetIndicesWithAllFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Returns

**int[]**
The hierarchy node indices.

### Description

Gets the indices for all hierarchy nodes that have all of the specified flags set.
