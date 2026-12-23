---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.TypeConverter_2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.TypeConverter_2.html"
source_sha256: a4535906db09e82283c6e7f524a011b2ce3ffe7cd2785fd1c863489802ed669d
---

# TypeConverter<T0,T1>

## Declaration

```csharp
public delegate TDestination TypeConverter<T0,T1>(ref TSource value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The source value to be converted. |

### Description

Represents the method that will handle converting an object of type `TSource` to an object of type `TDestination`.
