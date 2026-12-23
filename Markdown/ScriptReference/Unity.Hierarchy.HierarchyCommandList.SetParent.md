---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyCommandList.SetParent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyCommandList.SetParent.html"
source_sha256: 47872de077981fa9b1fc46d32c6d982f389cefcf992388e6624c6be12ccade61
---

# [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList.md).SetParent

## Declaration

```csharp
public bool SetParent(ref Unity.Hierarchy.HierarchyNode node,
ref Unity.Hierarchy.HierarchyNode parent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node to set a parent for. |
| parent | The hierarchy node to set as the parent node. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Sets the parent node of a hierarchy node.

---

## Declaration

```csharp
public bool SetParent(ref Unity.Hierarchy.HierarchyNode node,
ref Unity.Hierarchy.HierarchyNode parent,
int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| parent | The hierarchy node to set as a parent. |
| index | The index at which to insert the node in the parent's children list. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Sets the parent node of a hierarchy node.

The index maximum value is the parent's child count, or child count minus one if moving within the same parent.
