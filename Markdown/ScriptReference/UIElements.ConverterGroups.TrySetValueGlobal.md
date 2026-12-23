---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ConverterGroups.TrySetValueGlobal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ConverterGroups.TrySetValueGlobal.html"
source_sha256: 5a519cd61d7564e3f406c7820b4157049f0918b3ef69e714b3cfd4b43bebf195
---

# [ConverterGroups](UIElements.ConverterGroups.md).TrySetValueGlobal

## Declaration

```csharp
public static bool TrySetValueGlobal(ref TContainer container,
ref Unity.Properties.PropertyPath path,
TValue value,
out Unity.Properties.VisitReturnCode returnCode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container whose property needs to be set. |
| path | The path of the property to set. |
| value | The value to assign to the property. |
| returnCode | The return code of the conversion. |

### Returns

**bool**
`true` if the value was set correctly, and `false` otherwise.

### Description

Sets the value of a property at the given path to the given value, using the global converters.

This method isn't thread-safe.
