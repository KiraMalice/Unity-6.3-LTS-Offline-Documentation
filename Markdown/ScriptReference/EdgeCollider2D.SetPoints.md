---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EdgeCollider2D.SetPoints.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EdgeCollider2D.SetPoints.html"
source_sha256: 7c8e2f69b407569a800316cf60c58f9ebc24cf90e0cc6fc817e167d5a83898ab
---

# [EdgeCollider2D](EdgeCollider2D.md).SetPoints

## Declaration

```csharp
public bool SetPoints(List<Vector2> points);
```

### Parameters

| Parameter | Description |
| --- | --- |
| points | A list of [Vector2](Vector2.md) used to set the points. This list must contain at least two points. |

### Returns

**bool**
Returns true if the list contains two or more points and the points are correctly set. Returns false otherwise.

### Description

Sets all the points that define a set of continuous edges.

If the provided `points` list contains less than two points then `false` is returned indicating the points were not set. Any points that are not valid such as them being NaN or Infinite are set to [Vector2.zero](Vector2-zero.md).
