---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectInt.Contains.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectInt.Contains.html"
source_sha256: a412cb1449b584bc6aecdb343a2086e03174cc2f22789207b1eb8655f1be0c80
---

# [RectInt](RectInt.md).Contains

## Declaration

```csharp
public bool Contains(Vector2Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position to check. |

### Returns

**bool**
Whether the position is within the [RectInt](RectInt.md).

### Description

Returns true if the given position is within the [RectInt](RectInt.md).

A point is considered to lie within the RectInt if its coordinates are greater than or equal to the RectInt's min coordinates, and less than the RectInt's max coordinates.
