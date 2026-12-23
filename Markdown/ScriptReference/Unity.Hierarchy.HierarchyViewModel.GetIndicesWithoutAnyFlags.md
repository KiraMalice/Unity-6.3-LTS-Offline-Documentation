---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetIndicesWithoutAnyFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetIndicesWithoutAnyFlags.html"
source_sha256: c14b1aaf9be36086cda872bdb75394e338ba5677113001b66da2176fca946012
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).GetIndicesWithoutAnyFlags

## Declaration

```csharp
public int GetIndicesWithoutAnyFlags(Unity.Hierarchy.HierarchyNodeFlags flags,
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

Gets the indices of all hierarchy nodes that do not have any of the specified flags set.

---

## Declaration

```csharp
public int[] GetIndicesWithoutAnyFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Returns

**int[]**
The hierarchy node indices.

### Description

Gets the indices of all hierarchy nodes that do not have any of the specified flags set.
