---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EdgeCollider2D.GetPoints.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EdgeCollider2D.GetPoints.html"
source_sha256: d6594dcdff1985b9e9b7c0bf093165ba636b084d94a38427346bd19277e6c945
---

# [EdgeCollider2D](EdgeCollider2D.md).GetPoints

## Declaration

```csharp
public int GetPoints(List<Vector2> points);
```

### Parameters

| Parameter | Description |
| --- | --- |
| points | A list of [Vector2](Vector2.md) used to receive the points. |

### Returns

**int**
Returns the number of points placed in the `points` list.

### Description

Gets all the points that define a set of continuous edges.

Ensure the provided list capacity is large enough to contain all retrieved points you need. Unity automatically increases the list capacity if it is not large enough to contain all retrieved points. As the list is usually reused, it is recommended to make the list large enough to return a reasonable quantity of points for its expected use. If the list capacity does not need to be increased, then this function will not allocate any memory and no additional work is produced for the garbage collector.
