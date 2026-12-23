---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsComposer-rejectedGeometryCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsComposer-rejectedGeometryCount.html"
source_sha256: eaa2558fc6e5206320ceda8de83a974cf591df7ff0a747a7e3e11ced05859caa
---

# [PhysicsComposer](LowLevelPhysics2D.PhysicsComposer.md).rejectedGeometryCount

## Declaration

```csharp
public int rejectedGeometryCount;
```

### Description

Get the number of geometries that were rejected during the last Geometry Composition.
Geometry can be rejected for a number of reasons such as vertices being collinear or too close etc.
Whilst "pure" geometry is always valid, this geometry is meant to be used by physics which has constraints on what it can accept.
All geometry successfully created will always be valid when used by physics.
If you notice thin/small gaps in the composition, this is likely to be rejected geometry. Checking this property will help determine that.
