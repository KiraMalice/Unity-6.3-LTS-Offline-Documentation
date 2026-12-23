---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastResult-normal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastResult-normal.html"
source_sha256: b5c29b9c450eb8db8687170f9e2357ba3159e16d0a6a301c792a8ca966b6439c
---

# [PhysicsQuery.CastResult](LowLevelPhysics2D.PhysicsQuery.CastResult.md).normal

## Declaration

```csharp
public Vector2 normal;
```

### Description

The surface normal at the point of contact.
In all non-overlapped cases, this will be a unit-normal.
If there was an initial overlap, the normal will be zero (degenerate) along with the CastResult.fraction being zero.
