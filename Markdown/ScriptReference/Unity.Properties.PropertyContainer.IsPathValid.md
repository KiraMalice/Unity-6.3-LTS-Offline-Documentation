---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyContainer.IsPathValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyContainer.IsPathValid.html"
source_sha256: 173d78cd61221098d346573a335972b9b25d4918b1aaaa795e27b694021702ae
---

# [PropertyContainer](Unity.Properties.PropertyContainer.md).IsPathValid

## Declaration

```csharp
public static bool IsPathValid(TContainer container,
string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container tree to search. |
| path | The property path to resolve. |

### Returns

**bool**
`true` if a property can be found at path.

### Description

Returns `true` if a property exists at the specified [PropertyPath](Unity.Properties.PropertyPath.md).

---

## Declaration

```csharp
public static bool IsPathValid(TContainer container,
ref Unity.Properties.PropertyPath path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container tree to search. |
| path | The property path to resolve. |

### Returns

**bool**
`true` if a property can be found at path.

### Description

Returns `true` if a property exists at the specified [PropertyPath](Unity.Properties.PropertyPath.md).
