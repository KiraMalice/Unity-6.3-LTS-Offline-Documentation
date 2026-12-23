---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics.CapsuleGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics.CapsuleGeometry.html"
source_sha256: 1f9fb8473d75dc31f1edf0c071f1317b4a794f6eabcd6ccede2fb3c741b8a941
---

# CapsuleGeometry

struct in
UnityEngine.LowLevelPhysics

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

  

Implements interfaces:[IGeometry](LowLevelPhysics.IGeometry.md)

## Declaration

```csharp

```

### Description

Contains the basic geometric shape of a capsule.

When Unity retrieves the geometry from the [CapsuleCollider](CapsuleCollider.md), the [CapsuleCollider.direction](CapsuleCollider-direction.md) is not included. For this reason, you should assume the direction is always along the X axis.

### Properties

| Property | Description |
| --- | --- |
| [GeometryType](LowLevelPhysics.CapsuleGeometry.GeometryType.md) | Returns the geometry type of this shape, which is CapsuleGeometry. |
| [HalfLength](LowLevelPhysics.CapsuleGeometry.HalfLength.md) | The distance from the center of the shape to the center of either half-sphere at the caps. |
| [Radius](LowLevelPhysics.CapsuleGeometry.Radius.md) | The radius of the half-sphere at either cap of the capsule. |

### Constructors

| Constructor | Description |
| --- | --- |
| [CapsuleGeometry](LowLevelPhysics.CapsuleGeometry-ctor.md) | Create a capsule shape with the provided parameters. |
