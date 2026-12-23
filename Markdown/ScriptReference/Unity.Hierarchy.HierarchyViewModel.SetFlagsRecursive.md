---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.SetFlagsRecursive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.SetFlagsRecursive.html"
source_sha256: a77e3442d30ddef86a56b75a73ad40f6e54fc678e08206d07bd49d0d3175669d
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).SetFlagsRecursive

## Declaration

```csharp
public void SetFlagsRecursive(ref Unity.Hierarchy.HierarchyNode node,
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

Sets the specified flags recursively on the hierarchy node.

---

## Declaration

```csharp
public void SetFlagsRecursive(ReadOnlySpan<HierarchyNode> nodes,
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

Sets the specified flags recursively on the hierarchy nodes.
