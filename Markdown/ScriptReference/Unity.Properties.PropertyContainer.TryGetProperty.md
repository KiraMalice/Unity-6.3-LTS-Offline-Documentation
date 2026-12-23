---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyContainer.TryGetProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyContainer.TryGetProperty.html"
source_sha256: f6a8ece44da3388138e9cfde62c541ffbec00d13bf19d586a707443e3c37522a
---

# [PropertyContainer](Unity.Properties.PropertyContainer.md).TryGetProperty

## Declaration

```csharp
public static bool TryGetProperty(TContainer container,
ref Unity.Properties.PropertyPath path,
out Unity.Properties.IProperty property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container tree to search. |
| path | The property path to resolve. |
| property | When this method returns, contains the property associated with the specified path, if the property is found; otherwise, null. |

### Returns

**bool**
`true` if the property was found at the specified path; otherwise, `false`.

### Description

Gets an [IProperty](Unity.Properties.IProperty.md) on the specified container for the given [PropertyPath](Unity.Properties.PropertyPath.md).

While the container data is not actually read from or written to. The container itself is needed to resolve polymorphic fields and list elements.

---

## Declaration

```csharp
public static bool TryGetProperty(ref TContainer container,
ref Unity.Properties.PropertyPath path,
out Unity.Properties.IProperty property,
out Unity.Properties.VisitReturnCode returnCode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container tree to search. |
| path | The property path to resolve. |
| property | When this method returns, contains the property associated with the specified path, if the property is found; otherwise, null. |
| returnCode | When this method returns, contains the return code. |

### Returns

**bool**
`true` if the property was found at the specified path; otherwise, `false`.

### Description

Gets an [IProperty](Unity.Properties.IProperty.md) on the specified container for the given [PropertyPath](Unity.Properties.PropertyPath.md).

While the container data is not actually read from or written to. The container itself is needed to resolve polymorphic fields and list elements.
