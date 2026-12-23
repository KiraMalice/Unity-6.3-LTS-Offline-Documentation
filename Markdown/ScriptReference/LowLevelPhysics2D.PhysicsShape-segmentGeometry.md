---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-segmentGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-segmentGeometry.html"
source_sha256: 18c27a7acdaa6bc6248ab90fab39e44d6340567ddbee762c0b8fac3edcde19e9
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).segmentGeometry

## Declaration

```csharp
public LowLevelPhysics2D.SegmentGeometry segmentGeometry;
```

### Description

Get/Set the Segment associated with this shape.
When getting the shape geometry, the shape type must match the geometry type otherwise an warning will be produced and an invalid geometry will be returned.
Setting the geometry will change the type of shape represented even if the shape type was different before.
Setting the geometry will also result in waking the body the shape is attached to.
