---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.EnumerateNodesWithoutAllFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.EnumerateNodesWithoutAllFlags.html"
source_sha256: 5c92d7b261fed24bce2b4672716fab2a05d2f82ca54f97f714c84b4c202c3aaa
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).EnumerateNodesWithoutAllFlags

## Declaration

```csharp
public Unity.Hierarchy.HierarchyViewModelNodesEnumerable EnumerateNodesWithoutAllFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Returns

**HierarchyViewModelNodesEnumerable**
An enumerable of hierarchy node.

### Description

Gets an enumerable of all hierarchy nodes that do not have all of the specified flags set.
