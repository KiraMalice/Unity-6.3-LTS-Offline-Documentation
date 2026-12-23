---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2Int.RoundToInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2Int.RoundToInt.html"
source_sha256: ec4c537a517b26d652316e552ffa2f733d42383ce61bad576e6950af77e3dc57
---

# [Vector2Int](Vector2Int.md).RoundToInt

## Declaration

```csharp
public static Vector2Int RoundToInt(Vector2 v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| v | The Vector2 to convert. |

### Returns

**Vector2Int**
A rounded Vector2Int.

### Description

Converts a [Vector2](Vector2.md) to a [Vector2Int](Vector2Int.md) by doing a Round to each value.

As there is a conversion of float to integer, there is a loss of precision.
