---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.OverlapPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.OverlapPoint.html"
source_sha256: 01a66456d776efcef91c766c75f6b6ee1c9f418f00d80020579b4f6d62746523
---

# [Rigidbody2D](Rigidbody2D.md).OverlapPoint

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
Whether the point overlapped any of the [Rigidbody2D](Rigidbody2D.md) colliders.

### Description

Check if any of the [Rigidbody2D](Rigidbody2D.md) colliders overlap a point in space.

Any [EdgeCollider2D](EdgeCollider2D.md) attached to the [Rigidbody2D](Rigidbody2D.md) won't be checked for an overlapping point as they don't have any area therefore do not support this.
