---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2Int.Distance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2Int.Distance.html"
source_sha256: f5f87eec6cd5db13c48f0734568fc332c1cd9ac68d18b541fea9f7eb9af29e3c
---

# [Vector2Int](Vector2Int.md).Distance

## Declaration

```csharp
public static float Distance(Vector2Int a,
Vector2Int b);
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

Calculates the distance between two vectors.

`Vector2.Distance(a,b)` is the same as `(a-b).magnitude`.
