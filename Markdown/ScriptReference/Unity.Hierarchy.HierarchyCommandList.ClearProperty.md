---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyCommandList.ClearProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyCommandList.ClearProperty.html"
source_sha256: 863cd2ae41d772f72183b3501d884dd359970f18da7951f704228c7c0cfdc979
---

# [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList.md).ClearProperty

## Declaration

```csharp
public bool ClearProperty(ref HierarchyPropertyUnmanaged<T> property,
ref Unity.Hierarchy.HierarchyNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The hierarchy property. |
| node | The hierarchy node. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Clears a property value for the specified hierarchy node.

---

## Declaration

```csharp
public bool ClearProperty(ref Unity.Hierarchy.HierarchyPropertyString property,
ref Unity.Hierarchy.HierarchyNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The hierarchy property. |
| node | The hierarchy node. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Clears a property value for the specified hierarchy node.
