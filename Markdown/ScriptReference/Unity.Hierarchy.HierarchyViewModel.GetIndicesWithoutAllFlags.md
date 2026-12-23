---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetIndicesWithoutAllFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetIndicesWithoutAllFlags.html"
source_sha256: 2d087b2ec6b740c2857e702c8c42913684bbf0c4f80a2f88f683b33a4f59e2d5
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).GetIndicesWithoutAllFlags

## Declaration

```csharp
public int GetIndicesWithoutAllFlags(Unity.Hierarchy.HierarchyNodeFlags flags,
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

Gets the indices of all hierarchy nodes that do not have all of the specified flags set.

---

## Declaration

```csharp
public int[] GetIndicesWithoutAllFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Returns

**int[]**
The hierarchy node indices.

### Description

Gets the indices of all hierarchy nodes that do not have all of the specified flags set.
