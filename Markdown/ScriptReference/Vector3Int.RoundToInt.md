---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3Int.RoundToInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3Int.RoundToInt.html"
source_sha256: f9bbc8430e6453baa00ff0fb966f2fc069029b617918bc46b185a81c54e5895d
---

# [Vector3Int](Vector3Int.md).RoundToInt

## Declaration

```csharp
public static Vector3Int RoundToInt(Vector3 v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| v | The Vector3 to convert. |

### Returns

**Vector3Int**
The converted Vector3 as a Vector3Int.

### Description

Converts a [Vector3](Vector3.md) to a [Vector3Int](Vector3Int.md) by doing a Round to each value.

As there is a conversion of float to integer, there is a loss of precision.
