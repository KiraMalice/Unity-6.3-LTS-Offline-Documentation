---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3Int.Distance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3Int.Distance.html"
source_sha256: 7e0bf7f0720ed28f4674c99d587d6001044ba4c0518310d1edbe192ada00ab73
---

# [Vector3Int](Vector3Int.md).Distance

## Declaration

```csharp
public static float Distance(Vector3Int a,
Vector3Int b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The first vector to check. |
| b | The second vector to check. |

### Returns

**float**
The distance between `a` and `b`.

### Description

Calculates the distance between two given vectors.

`Vector3Int.Distance(a,b)` is the same as `(a-b).magnitude`.
