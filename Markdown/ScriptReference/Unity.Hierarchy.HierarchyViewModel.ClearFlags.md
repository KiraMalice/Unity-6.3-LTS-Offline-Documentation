---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.ClearFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.ClearFlags.html"
source_sha256: de3e4a286674cea8eb22cc00371322cbe7a7d9944a9a174cfe5ea19cbec97733
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).ClearFlags

## Declaration

```csharp
public void ClearFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Description

Clears the specified flags on all hierarchy nodes.

---

## Declaration

```csharp
public void ClearFlags(ref Unity.Hierarchy.HierarchyNode node,
Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| flags | The hierarchy node flags. |

### Description

Clears the specified flags on the hierarchy node.

---

## Declaration

```csharp
public int ClearFlags(ReadOnlySpan<HierarchyNode> nodes,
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

Clears the specified flags on the hierarchy nodes.

Null or invalid nodes are ignored.

---

## Declaration

```csharp
public int ClearFlags(ReadOnlySpan<int> indices,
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

Clears the specified flags on the hierarchy node indices.

Invalid node indices are ignored.
