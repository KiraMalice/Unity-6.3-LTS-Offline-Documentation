---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.Dot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.Dot.html"
source_sha256: 8e18a99906130dab547cff6d417f57d02ab6a19de2ef171e49c4d1b509e81a0c
---

# [Vector2](Vector2.md).Dot

## Declaration

```csharp
public static float Dot(Vector2 lhs,
Vector2 rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | The first vector. |
| rhs | The second vector. |

### Returns

**float**
The dot product of `lhs` and `rhs`.

### Description

Calculates the dot product of two vectors.

Returns `lhs` `.` `rhs`.  
  
For normalized vectors Dot returns 1 if they point in exactly the same direction;
-1 if they point in completely opposite directions; and a number in between for other
cases (e.g. Dot returns zero if vectors are perpendicular).  
  
For vectors of arbitrary length the Dot return values are similar: they get larger when the angle between vectors
decreases.
