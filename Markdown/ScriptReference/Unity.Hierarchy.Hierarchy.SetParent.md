---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.Hierarchy.SetParent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.Hierarchy.SetParent.html"
source_sha256: 1d3709a11826ec157f1f502e80eb8343a44716e8db2db5b90239e010ea35413c
---

# [Hierarchy](Unity.Hierarchy.Hierarchy.md).SetParent

## Declaration

```csharp
public void SetParent(ref Unity.Hierarchy.HierarchyNode node,
ref Unity.Hierarchy.HierarchyNode parent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| parent | The hierarchy node to set as a parent. |

### Description

Sets the parent of a hierarchy node.

---

## Declaration

```csharp
public void SetParent(ref Unity.Hierarchy.HierarchyNode node,
ref Unity.Hierarchy.HierarchyNode parent,
int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| parent | The hierarchy node to set as a parent. |
| index | The index at which to insert the node in the parent's children list. |

### Description

Sets the parent of a hierarchy node.

The index maximum value is the parent's child count, or child count minus one if moving within the same parent.
