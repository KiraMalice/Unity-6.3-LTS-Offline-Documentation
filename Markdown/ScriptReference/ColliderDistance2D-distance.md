---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ColliderDistance2D-distance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ColliderDistance2D-distance.html"
source_sha256: dcc6cee3e92a063c652ab6f1f883913caf1ff4813df0bb0bae9ba1789181279f
---

# [ColliderDistance2D](ColliderDistance2D.md).distance

## Declaration

```csharp
public float distance;
```

### Description

Gets the distance between two colliders.

The distance between two colliders is defined as the length of a [Vector2](Vector2.md) between [pointA](ColliderDistance2D-pointA.md) and [pointB](ColliderDistance2D-pointB.md). The [distance](ColliderDistance2D-distance.md) between these points can be positive indicating that the [Collider2D](Collider2D.md) are separated (not overlapped), zero indicating that they are touching (but not overlapped) or negative indicating that they are overlapped.
