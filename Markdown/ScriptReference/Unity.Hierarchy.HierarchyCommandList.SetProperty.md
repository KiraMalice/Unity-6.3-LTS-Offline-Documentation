---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyCommandList.SetProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyCommandList.SetProperty.html"
source_sha256: da194fbfb63e2d23722046d46ecd068fbecc901d5cab8870076dc1db53c3ffdc
---

# [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList.md).SetProperty

## Declaration

```csharp
public bool SetProperty(ref HierarchyPropertyUnmanaged<T> property,
ref Unity.Hierarchy.HierarchyNode node,
T value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The property. |
| node | The hierarchy node. |
| value | The property value. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Sets a value for a property of a hierarchy node.

---

## Declaration

```csharp
public bool SetProperty(ref Unity.Hierarchy.HierarchyPropertyString property,
ref Unity.Hierarchy.HierarchyNode node,
string value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The property. |
| node | The hierarchy node. |
| value | The property value. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Sets a value for a property of a hierarchy node
