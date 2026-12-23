---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IProperty_1.SetValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IProperty_1.SetValue.html"
source_sha256: 1d8c22ed15d5fbad84345db26ca2421da6c0b9d03172a8fa4f518f5d986d987c
---

# [IProperty<T0>](Unity.Properties.IProperty_1.md).SetValue

## Declaration

```csharp
public void SetValue(ref TContainer container,
object value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container whose property value will be set. |
| value | The new property value. |

### Returns

**void**
`true` if the value was set; otherwise, `false`.

### Description

Sets the property value of a specified container.
