---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ConverterGroup.TryConvert.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ConverterGroup.TryConvert.html"
source_sha256: a37476f5f18f6da2bfdad23e38ba75c7199adcaf1cb1e8c177ea9a8ff1546f48
---

# [ConverterGroup](UIElements.ConverterGroup.md).TryConvert

## Declaration

```csharp
public bool TryConvert(ref TSource source,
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

Converts the specified value from `TSource` to `TDestination` using only the converter group.
