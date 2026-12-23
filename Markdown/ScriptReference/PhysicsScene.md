---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene.html"
source_sha256: 744e4a74c07720f307017532b89bd9a87175a268aa4f80d1ed7631cc4eab8e4f
---

# PhysicsScene

struct in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

Represents a single instance of a 3D physics Scene.

### Public Methods

| Method | Description |
| --- | --- |
| [BoxCast](PhysicsScene.BoxCast.md) | Casts the box along a ray and returns detailed information on what was hit. |
| [CapsuleCast](PhysicsScene.CapsuleCast.md) | Casts a capsule against all colliders in this physics scene and returns detailed information on what was hit. |
| [InterpolateBodies](PhysicsScene.InterpolateBodies.md) | Interpolates Rigidbodies in this PhysicsScene. |
| [IsEmpty](PhysicsScene.IsEmpty.md) | Gets whether the physics Scene is empty or not. |
| [IsValid](PhysicsScene.IsValid.md) | Gets whether the physics Scene is valid or not. |
| [OverlapBox](PhysicsScene.OverlapBox.md) | Find all colliders touching or inside of the given box, and store them into the buffer. |
| [OverlapCapsule](PhysicsScene.OverlapCapsule.md) | Check the given capsule against the physics world and return all overlapping colliders in the user-provided buffer. |
| [OverlapSphere](PhysicsScene.OverlapSphere.md) | Computes and stores colliders touching or inside the sphere into the provided buffer. |
| [Raycast](PhysicsScene.Raycast.md) | Casts a ray, from point origin, in direction direction, of length maxDistance, against all colliders in the Scene. |
| [ReleaseLastSimulationStepBuffers](PhysicsScene.ReleaseLastSimulationStepBuffers.md) | Clear and deallocate the simulation results. |
| [ResetInterpolationPoses](PhysicsScene.ResetInterpolationPoses.md) | Resets the Transform positions of interpolated and extrapolated Rigidbodies in this PhysicsScene to Rigidbody.position and Transform rotations to Rigidbody.rotation. |
| [RunSimulationStages](PhysicsScene.RunSimulationStages.md) | Runs specified physics simulation stages on this physics scene. |
| [Simulate](PhysicsScene.Simulate.md) | Simulate physics associated with this PhysicsScene. |
| [SphereCast](PhysicsScene.SphereCast.md) | Casts a sphere along a ray and returns detailed information on what was hit. |
