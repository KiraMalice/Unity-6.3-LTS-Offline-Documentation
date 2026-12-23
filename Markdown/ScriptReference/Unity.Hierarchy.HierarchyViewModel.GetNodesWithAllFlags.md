---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetNodesWithAllFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetNodesWithAllFlags.html"
source_sha256: 5d043c1a87aa7867c5f9f6d945ea8b430551ba34b17e79d0ba69768ed02cee16
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).GetNodesWithAllFlags

## Declaration

```csharp
public int GetNodesWithAllFlags(Unity.Hierarchy.HierarchyNodeFlags flags,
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

Gets all hierarchy nodes that have all of the specified flags set.

---

## Declaration

```csharp
public HierarchyNode[] GetNodesWithAllFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Returns

**HierarchyNode[]**
The hierarchy nodes.

### Description

Gets all hierarchy nodes that have all of the specified flags set.
