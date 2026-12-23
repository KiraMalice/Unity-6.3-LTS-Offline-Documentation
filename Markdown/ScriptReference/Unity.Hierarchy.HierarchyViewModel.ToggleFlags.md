---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.ToggleFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.ToggleFlags.html"
source_sha256: 900b9db5e271d9141bdd1241ef27c9cd24f117932dfae44460706762da55dc07
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).ToggleFlags

## Declaration

```csharp
public void ToggleFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Description

Toggles the specified flags on all hierarchy nodes.

---

## Declaration

```csharp
public void ToggleFlags(ref Unity.Hierarchy.HierarchyNode node,
Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| flags | The hierarchy node flags. |

### Description

Toggles the specified flags on the hierarchy node.

---

## Declaration

```csharp
public int ToggleFlags(ReadOnlySpan<HierarchyNode> nodes,
Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nodes | The hierarchy nodes. |
| flags | The hierarchy node flags. |

### Returns

**int**
The number of nodes that had their flags cleared.

### Description

Toggles the specified flags on the hierarchy nodes.

Null or invalid nodes are ignored.

---

## Declaration

```csharp
public int ToggleFlags(ReadOnlySpan<int> indices,
Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| indices | The hierarchy node indices. |
| flags | The hierarchy node flags. |

### Returns

**int**
The number of nodes that had their flags cleared.

### Description

Toggles the specified flags on the hierarchy node indices.

Invalid node indices are ignored.
