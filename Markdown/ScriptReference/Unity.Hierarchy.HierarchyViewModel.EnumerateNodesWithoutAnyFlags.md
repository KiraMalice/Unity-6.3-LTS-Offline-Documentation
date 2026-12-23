---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.EnumerateNodesWithoutAnyFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.EnumerateNodesWithoutAnyFlags.html"
source_sha256: 430d3257d2e80bc0efa2d5ed378743f35c82c6813f1fbe0e81a6032c08fcf64e
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).EnumerateNodesWithoutAnyFlags

## Declaration

```csharp
public Unity.Hierarchy.HierarchyViewModelNodesEnumerable EnumerateNodesWithoutAnyFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Returns

**HierarchyViewModelNodesEnumerable**
An enumerable of hierarchy node.

### Description

Gets an enumerable of all hierarchy nodes that do not have any of the specified flags set.
