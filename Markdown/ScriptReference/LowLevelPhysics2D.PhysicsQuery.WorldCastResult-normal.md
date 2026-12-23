---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldCastResult-normal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldCastResult-normal.html"
source_sha256: ea1a60b1e4cd90ff766c399ed0cfa1acc42766c01cc83c8d6666166e952d9fb3
---

# [PhysicsQuery.WorldCastResult](LowLevelPhysics2D.PhysicsQuery.WorldCastResult.md).normal

## Declaration

```csharp
public Vector2 normal;
```

### Description

The surface normal at the point of contact.
In all non-overlapped cases, this will be a unit-normal.
If there was an initial overlap, the normal will be zero (degenerate) along with the WorldCastResult.fraction being zero and WorldCastResult.point being an arbitrary point in the overlapped region.
See WorldCastResult.point.
