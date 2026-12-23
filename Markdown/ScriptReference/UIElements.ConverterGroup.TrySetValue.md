---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ConverterGroup.TrySetValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ConverterGroup.TrySetValue.html"
source_sha256: b280d10588af5d7953d59eca933ba196479a327719bcd9abe914e39172f2fc74
---

# [ConverterGroup](UIElements.ConverterGroup.md).TrySetValue

## Declaration

```csharp
public bool TrySetValue(ref TContainer container,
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

Sets the value of a property at the given path to the given value, using this converter group or the global ones.

This method isn't thread-safe.
