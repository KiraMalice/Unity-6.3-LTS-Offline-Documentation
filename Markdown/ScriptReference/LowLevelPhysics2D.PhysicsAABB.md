---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsAABB.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsAABB.html"
source_sha256: 4e3ebf409efea6ba7f76c57b27a4c982fd1b0aa3bbbb5451bab4fada6941e5d6
---

# PhysicsAABB

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Represents a 2D axis-aligned bounding-box.

### Properties

| Property | Description |
| --- | --- |
| [center](LowLevelPhysics2D.PhysicsAABB-center.md) | Get the center of the AABB. |
| [extents](LowLevelPhysics2D.PhysicsAABB-extents.md) | Get the extents (half size) of the AABB. |
| [isValid](LowLevelPhysics2D.PhysicsAABB-isValid.md) | Check if the AABB is valid. To be valid, PhysicsAABB.upperBound should be equal to or above PhysicsAABB.lowerBound. |
| [lowerBound](LowLevelPhysics2D.PhysicsAABB-lowerBound.md) | The lower-left bounding vertex. This should be equal to or lower than PhysicsAABB.upperBound. |
| [normalized](LowLevelPhysics2D.PhysicsAABB-normalized.md) | Get a new normalized copy of the AABB ensuring that PhysicsAABB.lowerBound is lower than or equal to PhysicsAABB.upperBound. |
| [perimeter](LowLevelPhysics2D.PhysicsAABB-perimeter.md) | Get the perimeter length of the AABB, which is twice the sum of its width and height. |
| [upperBound](LowLevelPhysics2D.PhysicsAABB-upperBound.md) | The upper-right bounding vertex. This should be equal to or above PhysicsAABB.lowerBound. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsAABB](LowLevelPhysics2D.PhysicsAABB-ctor.md) | Create an axis-aligned bounding-box with the specified bounds. |

### Public Methods

| Method | Description |
| --- | --- |
| [CastRay](LowLevelPhysics2D.PhysicsAABB.CastRay.md) | Perform a raycast against this AABB. Nothing will be detected if the ray starts inside the AABB. To check if the ray starts inside the AABB use PhysicsAABB.OverlapPoint. |
| [Contains](LowLevelPhysics2D.PhysicsAABB.Contains.md) | Checks if the AABB contains (completely encapsulates) the specified AABB. |
| [Normalize](LowLevelPhysics2D.PhysicsAABB.Normalize.md) | Normalize the AABB ensuring that PhysicsAABB.lowerBound is lower than or equal to PhysicsAABB.upperBound. |
| [Overlap](LowLevelPhysics2D.PhysicsAABB.Overlap.md) | Check if the specified AABB overlaps this AABB. |
| [OverlapPoint](LowLevelPhysics2D.PhysicsAABB.OverlapPoint.md) | Check if the specified point overlaps this AABB. |
| [Union](LowLevelPhysics2D.PhysicsAABB.Union.md) | Create a union of the specified AABB and this AABB where resulting AABB completely encapsulates both AABB. |
