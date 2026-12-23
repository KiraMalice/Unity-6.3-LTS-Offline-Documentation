---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetNodesWithAnyFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetNodesWithAnyFlags.html"
source_sha256: 7b8aafece2f28ee32522410fdfbfe9968a710e97c9fe62695bfb3196aa26fbc6
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).GetNodesWithAnyFlags

## Declaration

```csharp
public int GetNodesWithAnyFlags(Unity.Hierarchy.HierarchyNodeFlags flags,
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

Gets all hierarchy nodes that have any of the specified flags set.

---

## Declaration

```csharp
public HierarchyNode[] GetNodesWithAnyFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Returns

**HierarchyNode[]**
The hierarchy nodes.

### Description

Gets all hierarchy nodes that have any of the specified flags set.
