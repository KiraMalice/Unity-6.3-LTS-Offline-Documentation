---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.SetFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.SetFlags.html"
source_sha256: b2a35b728cc2428b15b513de2c38dafa9aa1c41980f128603bc251da79dc3070
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).SetFlags

## Declaration

```csharp
public void SetFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Description

Sets the specified flags on all hierarchy nodes.

---

## Declaration

```csharp
public void SetFlags(ref Unity.Hierarchy.HierarchyNode node,
Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| flags | The hierarchy node flags. |

### Description

Sets the specified flags on the hierarchy node.

---

## Declaration

```csharp
public int SetFlags(ReadOnlySpan<HierarchyNode> nodes,
Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nodes | The hierarchy nodes. |
| flags | The hierarchy node flags. |

### Returns

**int**
The number of nodes that had their flags set.

### Description

Sets the specified flags on the hierarchy nodes.

Null or invalid nodes are ignored.

---

## Declaration

```csharp
public int SetFlags(ReadOnlySpan<int> indices,
Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| indices | The hierarchy node indices. |
| flags | The hierarchy node flags. |

### Returns

**int**
The number of nodes that had their flags set.

### Description

Sets the specified flags on the hierarchy node indices.

Invalid node indices are ignored.
