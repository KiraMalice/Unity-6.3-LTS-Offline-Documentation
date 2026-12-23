---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyContainer.TrySetValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyContainer.TrySetValue.html"
source_sha256: b11d1472fe8056d113f5d83d3f32191ce9be37f53bd5070bc6bc76b36f20d82e
---

# [PropertyContainer](Unity.Properties.PropertyContainer.md).TrySetValue

## Declaration

```csharp
public static bool TrySetValue(TContainer container,
string name,
TValue value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container whose property will be set. |
| name | The name of the property to set. |
| value | The value to assign to the property. |

### Returns

**bool**
`true` if the value was set correctly; `false` otherwise.

### Description

Tries to set the value of a property at the given path to the given value.

This method is NOT thread safe.

---

## Declaration

```csharp
public static bool TrySetValue(TContainer container,
ref Unity.Properties.PropertyPath path,
TValue value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container whose property will be set. |
| path | The path of the property to set. |
| value | The value to assign to the property. |

### Returns

**bool**
`true` if the value was set correctly; `false` otherwise.

### Description

Tries to set the value of a property at the given path to the given value.

This method is NOT thread safe.

---

## Declaration

```csharp
public static bool TrySetValue(ref TContainer container,
ref Unity.Properties.PropertyPath path,
TValue value,
out Unity.Properties.VisitReturnCode returnCode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container whose property will be set. |
| path | The path of the property to set. |
| value | The value to assign to the property. |
| returnCode | When this method returns, contains the return code. |

### Returns

**bool**
`true` if the value was set correctly; `false` otherwise.

### Description

Tries to set the value of a property at the given path to the given value.

This method is NOT thread safe.
