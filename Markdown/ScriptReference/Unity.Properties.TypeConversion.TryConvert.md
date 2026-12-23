---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.TypeConversion.TryConvert.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.TypeConversion.TryConvert.html"
source_sha256: a65e561ad07ead410fd73832c7b964368246f10c5877a0602aeb506ce65f472f
---

# [TypeConversion](Unity.Properties.TypeConversion.md).TryConvert

## Declaration

```csharp
public static bool TryConvert(ref TSource source,
out TDestination destination);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | The source value to convert. |
| destination | When this method returns, contains the converted destination value if the conversion succeeded; otherwise, default. |

### Returns

**bool**
`true` if the conversion succeeded; otherwise, `false`.

### Description

Converts the specified value from `TSource` to `TDestination`.
