---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene2D.html"
source_sha256: da17517390b23b995e3fec6b75f36933db751a8d1be01a961a475bc2f0a11c33
---

# PhysicsScene2D

struct in
UnityEngine

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Represents a single instance of a 2D physics Scene.

A 2D physics Scene owns all 2D physics component objects added to it and can perform a simulation of them as well as execute queries against them. All of this functionality is isolated from any other physics Scene. Using this, multiple independent physics Scenes can coexist.

### Properties

| Property | Description |
| --- | --- |
| [subStepCount](PhysicsScene2D-subStepCount.md) | The number of simulation sub-steps that occurred during the last simulation step. |
| [subStepLostTime](PhysicsScene2D-subStepLostTime.md) | The amount of simulation time that has been "lost" due to simulation sub-stepping hitting the maximum number of allowed sub-steps. |

### Public Methods

| Method | Description |
| --- | --- |
| [BoxCast](PhysicsScene2D.BoxCast.md) | Casts a box against colliders in the PhysicsScene2D, returning the first intersection only. |
| [CapsuleCast](PhysicsScene2D.CapsuleCast.md) | Casts a capsule against colliders in the PhysicsScene2D, returning the first intersection only. |
| [CircleCast](PhysicsScene2D.CircleCast.md) | Casts a circle against colliders in the PhysicsScene2D, returning the first intersection only. |
| [GetRayIntersection](PhysicsScene2D.GetRayIntersection.md) | Cast a 3D ray against the 2D Colliders in the Scene. |
| [IsEmpty](PhysicsScene2D.IsEmpty.md) | Determines whether the physics Scene is empty or not. |
| [IsValid](PhysicsScene2D.IsValid.md) | Determines whether the physics Scene is valid or not. |
| [Linecast](PhysicsScene2D.Linecast.md) | Casts a line segment against colliders in the PhysicsScene2D, returning the first intersection only. |
| [OverlapArea](PhysicsScene2D.OverlapArea.md) | Checks an area (non-rotated box) against Colliders in the PhysicsScene2D, returning the first intersection only. |
| [OverlapBox](PhysicsScene2D.OverlapBox.md) | Checks a box against Colliders in the PhysicsScene2D, returning the first intersection only. |
| [OverlapCapsule](PhysicsScene2D.OverlapCapsule.md) | Checks a capsule against Colliders in the PhysicsScene2D, returning the first intersection only. |
| [OverlapCircle](PhysicsScene2D.OverlapCircle.md) | Checks a circle against Colliders in the PhysicsScene2D, returning the first intersection only. |
| [OverlapPoint](PhysicsScene2D.OverlapPoint.md) | Checks a point against Colliders in the PhysicsScene2D, returning the first intersection only. |
| [Raycast](PhysicsScene2D.Raycast.md) | Casts a ray against colliders in the PhysicsScene2D, returning the first intersection only. |
| [Simulate](PhysicsScene2D.Simulate.md) | Simulate physics associated with this PhysicsScene. |

### Static Methods

| Method | Description |
| --- | --- |
| [OverlapCollider](PhysicsScene2D.OverlapCollider.md) | Checks a Collider against Colliders in the PhysicsScene2D, returning all intersections. |
