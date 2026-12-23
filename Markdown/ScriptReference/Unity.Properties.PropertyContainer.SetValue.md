---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyContainer.SetValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyContainer.SetValue.html"
source_sha256: 9e2746d71d1e69fdfb008d72b8a4c44d34a5b3b52896b9674b6ac27574706971
---

# [PropertyContainer](Unity.Properties.PropertyContainer.md).SetValue

## Declaration

```csharp
public static void SetValue(TContainer container,
string name,
TValue value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container whose property will be set. |
| name | The name of the property to set. |
| value | The value to assign to the property. |

### Description

Sets the value of a property by name to the given value.

This method is NOT thread safe.

---

## Declaration

```csharp
public static void SetValue(TContainer container,
ref Unity.Properties.PropertyPath path,
TValue value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container whose property will be set. |
| path | The path of the property to set. |
| value | The value to assign to the property. |

### Description

Sets the value of a property at the given path to the given value.

This method is NOT thread safe.
