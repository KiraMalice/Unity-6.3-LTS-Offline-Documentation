---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetNodesWithoutAnyFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetNodesWithoutAnyFlags.html"
source_sha256: 00bf1eac162bd924cf0a911a3e40dfc7399649b37325b08e148b492b74ba897d
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).GetNodesWithoutAnyFlags

## Declaration

```csharp
public int GetNodesWithoutAnyFlags(Unity.Hierarchy.HierarchyNodeFlags flags,
Span<HierarchyNode> outNodes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |
| outNodes | The hierarchy nodes. |

### Returns

**int**
The number of nodes written in the span.

### Description

Gets all hierarchy nodes that do not have any of the specified flags set.

---

## Declaration

```csharp
public HierarchyNode[] GetNodesWithoutAnyFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Returns

**HierarchyNode[]**
The hierarchy nodes.

### Description

Gets all hierarchy nodes that do not have any of the specified flags set.
