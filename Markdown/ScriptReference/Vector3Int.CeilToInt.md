---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3Int.CeilToInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3Int.CeilToInt.html"
source_sha256: 97c6823a9c433ecc350b8266021a30be68f761bc876d53285f1b67f8aa9ca0d3
---

# [Vector3Int](Vector3Int.md).CeilToInt

## Declaration

```csharp
public static Vector3Int CeilToInt(Vector3 v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| v | The Vector3 to convert. |

### Returns

**Vector3Int**
The converted vector as a Vector3Int.

### Description

Converts a [Vector3](Vector3.md) to a [Vector3Int](Vector3Int.md) by doing a Ceiling to each value.

As there is a conversion of float to integer, there is a loss of precision.
