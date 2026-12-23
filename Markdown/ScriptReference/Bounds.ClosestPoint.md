---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Bounds.ClosestPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Bounds.ClosestPoint.html"
source_sha256: 1374ffb286051478467585e21ac3cdfb80749f621e213e9ee9787a5ae916b51b
---

# [Bounds](Bounds.md).ClosestPoint

## Declaration

```csharp
public Vector3 ClosestPoint(Vector3 point);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | Arbitrary point. |

### Returns

**Vector3**
The point on the bounding box or inside the bounding box.

### Description

The closest point on the bounding box.

If the point is inside the bounding box, unmodified point position will be returned.
