---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ColliderDistance2D-normal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ColliderDistance2D-normal.html"
source_sha256: d299f8524ddfb0eb126cdd426bba40f4641616d42b66a4ee8ba9012003a2dc72
---

# [ColliderDistance2D](ColliderDistance2D.md).normal

## Declaration

```csharp
public Vector2 normal;
```

### Description

A normalized vector that points from `pointB` to `pointA`.

The normalized vector points from [pointB](ColliderDistance2D-pointB.md) to [pointA](ColliderDistance2D-pointA.md). When it is scaled with the [distance](ColliderDistance2D-distance.md) is produces a vector that can be used to move the [Collider2D](Collider2D.md) so that they are no longer overlapped (if the [distance](ColliderDistance2D-distance.md) is negative) or so they are touching (if the [distance](ColliderDistance2D-distance.md) is positive).
