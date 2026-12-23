---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.ToggleFlagsRecursive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.ToggleFlagsRecursive.html"
source_sha256: 6e190cfe36d3429851ffb5030354e696036588f39050503f79b8ae27bf363630
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).ToggleFlagsRecursive

## Declaration

```csharp
public void ToggleFlagsRecursive(ref Unity.Hierarchy.HierarchyNode node,
Unity.Hierarchy.HierarchyNodeFlags flags,
Unity.Hierarchy.HierarchyTraversalDirection direction);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| flags | The hierarchy node flags. |
| direction | The direction of the recursion operation. |

### Description

Toggles the specified flags recursively on the hierarchy node.

---

## Declaration

```csharp
public void ToggleFlagsRecursive(ReadOnlySpan<HierarchyNode> nodes,
Unity.Hierarchy.HierarchyNodeFlags flags,
Unity.Hierarchy.HierarchyTraversalDirection direction);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nodes | The hierarchy nodes. |
| flags | The hierarchy node flags. |
| direction | The direction of the recursion operation. |

### Description

Toggles the specified flags recursively on the hierarchy nodes.
