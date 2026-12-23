---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.ClearFlagsRecursive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.ClearFlagsRecursive.html"
source_sha256: 3af1e2abe43c28c17e42c671914d131e52f3a0afacc55bb3fc63a975a211e235
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).ClearFlagsRecursive

## Declaration

```csharp
public void ClearFlagsRecursive(ref Unity.Hierarchy.HierarchyNode node,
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

Clears the specified flags recursively on the hierarchy node.

---

## Declaration

```csharp
public void ClearFlagsRecursive(ReadOnlySpan<HierarchyNode> nodes,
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

Clears the specified flags recursively on the hierarchy nodes.
