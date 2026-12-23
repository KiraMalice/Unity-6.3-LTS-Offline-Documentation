---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetNodesWithoutAllFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetNodesWithoutAllFlags.html"
source_sha256: 644e19350ef76f543cbfd778143b7563678ae18b565da7b83ff2d76d637a1414
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).GetNodesWithoutAllFlags

## Declaration

```csharp
public int GetNodesWithoutAllFlags(Unity.Hierarchy.HierarchyNodeFlags flags,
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

Gets all hierarchy nodes that do not have all of the specified flags set.

---

## Declaration

```csharp
public HierarchyNode[] GetNodesWithoutAllFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Returns

**HierarchyNode[]**
The hierarchy nodes.

### Description

Gets all hierarchy nodes that do not have all of the specified flags set.
