---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsDestructor.FragmentResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsDestructor.FragmentResult.html"
source_sha256: 4e4a86bf50e2d380d5fe5e3db7c0bee7bfe941d8a4311547791cf589a99b6005
---

# FragmentResult

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The result of a fragment operation. This must be disposed of after use otherwise leaks will occur.
See [PhysicsDestructor.Fragment](LowLevelPhysics2D.PhysicsDestructor.Fragment.md).

### Properties

| Property | Description |
| --- | --- |
| [brokenGeometry](LowLevelPhysics2D.PhysicsDestructor.FragmentResult-brokenGeometry.md) | The geometry that was fragmented (broken). |
| [transform](LowLevelPhysics2D.PhysicsDestructor.FragmentResult-transform.md) | The transform used when fragmenting. All returned geometry uses this. |
| [unbrokenGeometry](LowLevelPhysics2D.PhysicsDestructor.FragmentResult-unbrokenGeometry.md) | The geometry that was not fragmented (unbroken). |
| [unbrokenGeometryIslands](LowLevelPhysics2D.PhysicsDestructor.FragmentResult-unbrokenGeometryIslands.md) | The geometry islands indicating how polygons are connected together. Each generated polygon belongs to a unique island defining a set of polygons that are connected together as they share edges. The array returned contains a series of ranges where each range is a unique connected island where the range indicates both the start index and length of the original polygon indices. The number of discovered unique islands is defined by the size of the returned array. This is only populated when fragmenting with a mask with PhysicsDestructor.Fragment; otherwise it returns an empty array. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](LowLevelPhysics2D.PhysicsDestructor.FragmentResult.Dispose.md) | Dispose of the fragment result. |
