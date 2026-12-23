---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.ChainGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.ChainGeometry.html"
source_sha256: d692cd90f32c8d4efa2f9c73610d13a037f0ffd20acedc2af6c09bd85761b7c7
---

# ChainGeometry

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The geometry of a chain of ChainSegment.

### Properties

| Property | Description |
| --- | --- |
| [isValid](LowLevelPhysics2D.ChainGeometry-isValid.md) | Check if the geometry is valid or not. |
| [vertices](LowLevelPhysics2D.ChainGeometry-vertices.md) | Get the geometry vertices. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ChainGeometry](LowLevelPhysics2D.ChainGeometry-ctor.md) | Create the geometry of a Chain using the specified vertices. |

### Public Methods

| Method | Description |
| --- | --- |
| [CalculateAABB](LowLevelPhysics2D.ChainGeometry.CalculateAABB.md) | Calculate the AABB of the geometry. |
| [CastRay](LowLevelPhysics2D.ChainGeometry.CastRay.md) | Calculate if a world ray intersects the geometry. See CastResult. |
| [CastShape](LowLevelPhysics2D.ChainGeometry.CastShape.md) | Calculate if a cast shape intersects the geometry. Initially touching shapes are treated as a miss. You should check for overlap first if initial overlap is required. See CastShapeInput and CastResult. |
| [ClosestPoint](LowLevelPhysics2D.ChainGeometry.ClosestPoint.md) | Calculate the closest point on this geometry to the specified point. |
