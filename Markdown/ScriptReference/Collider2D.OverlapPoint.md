---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.OverlapPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.OverlapPoint.html"
source_sha256: 6357f66ed022c60261e6dfe90dc014d6ca55a75dbf75bedd07e4c156421dd7fb
---

# [Collider2D](Collider2D.md).OverlapPoint

## Declaration

```csharp
public bool OverlapPoint(Vector2 point);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | A point in world space. |

### Returns

**bool**
Does `point` overlap the collider?

### Description

Check if a collider overlaps a point in space.

This will always return false when used on an [EdgeCollider2D](EdgeCollider2D.md).
