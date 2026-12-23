---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ConverterGroups.TryConvert.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ConverterGroups.TryConvert.html"
source_sha256: bb755f66ec589b3afff683166de7ed4405230d4975c1892bc93d6f965be8b51a
---

# [ConverterGroups](UIElements.ConverterGroups.md).TryConvert

## Declaration

```csharp
public static bool TryConvert(ref TSource source,
out TDestination destination);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | The source value to convert. |
| destination | The converted destination value if the conversion succeeded, and the default value otherwise. |

### Returns

**bool**
`true` if the conversion succeeded, and `false` otherwise.

### Description

Converts the specified value from `TSource` to `TDestination` using the registered global converters.
