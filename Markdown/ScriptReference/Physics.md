---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.html"
source_sha256: 34cf0eda6467e29d8d46ca898fb55a84e2b9fb1498cac226f2772c94f9987210
---

# Physics

class in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

Global physics properties and helper methods.

### Static Properties

| Property | Description |
| --- | --- |
| [AllLayers](Physics.AllLayers.md) | Layer mask constant to select all layers. |
| [bounceThreshold](Physics-bounceThreshold.md) | Two colliding objects with a relative velocity below this will not bounce (default 2). Must be positive. |
| [clothGravity](Physics-clothGravity.md) | Cloth Gravity setting. Set gravity for all cloth components. |
| [defaultContactOffset](Physics-defaultContactOffset.md) | The default contact offset of the newly created colliders. |
| [defaultMaxAngularSpeed](Physics-defaultMaxAngularSpeed.md) | Default maximum angular speed of the dynamic Rigidbody, in radians (default 50). |
| [defaultMaxDepenetrationVelocity](Physics-defaultMaxDepenetrationVelocity.md) | The maximum default velocity needed to move a Rigidbody's collider out of another collider's surface penetration. Must be positive. |
| [defaultPhysicsScene](Physics-defaultPhysicsScene.md) | The PhysicsScene automatically created when Unity starts. |
| [DefaultRaycastLayers](Physics.DefaultRaycastLayers.md) | Layer mask constant to select default raycast layers. |
| [defaultSolverIterations](Physics-defaultSolverIterations.md) | The defaultSolverIterations determines how accurately Rigidbody joints and collision contacts are resolved. (default 6). Must be positive. |
| [defaultSolverVelocityIterations](Physics-defaultSolverVelocityIterations.md) | The defaultSolverVelocityIterations affects how accurately the Rigidbody joints and collision contacts are resolved. (default 1). Must be positive. |
| [gravity](Physics-gravity.md) | The gravity applied to all rigid bodies in the Scene. |
| [IgnoreRaycastLayer](Physics.IgnoreRaycastLayer.md) | Layer mask constant to select ignore raycast layer. |
| [improvedPatchFriction](Physics-improvedPatchFriction.md) | Enables an improved patch friction mode that guarantees static and dynamic friction do not exceed analytical results. |
| [interCollisionDistance](Physics-interCollisionDistance.md) | Sets the minimum separation distance for cloth inter-collision. |
| [interCollisionStiffness](Physics-interCollisionStiffness.md) | Sets the cloth inter-collision stiffness. |
| [invokeCollisionCallbacks](Physics-invokeCollisionCallbacks.md) | Whether or not MonoBehaviour collision messages will be sent by the physics system. |
| [queriesHitBackfaces](Physics-queriesHitBackfaces.md) | Whether physics queries should hit back-face triangles. |
| [queriesHitTriggers](Physics-queriesHitTriggers.md) | Specifies whether queries (raycasts, spherecasts, overlap tests, etc.) hit Triggers by default. |
| [reuseCollisionCallbacks](Physics-reuseCollisionCallbacks.md) | Determines whether the garbage collector should reuse only a single instance of a Collision type for all collision callbacks. |
| [simulationMode](Physics-simulationMode.md) | Controls when Unity executes the physics simulation. |
| [sleepThreshold](Physics-sleepThreshold.md) | The mass-normalized energy threshold, below which objects start going to sleep. |

### Static Methods

| Method | Description |
| --- | --- |
| [BakeMesh](Physics.BakeMesh.md) | Prepares the mesh for use with a MeshCollider and uses default cooking options. |
| [BoxCast](Physics.BoxCast.md) | Casts the box along a ray and returns detailed information on what was hit. |
| [BoxCastAll](Physics.BoxCastAll.md) | Like Physics.BoxCast, but returns all hits. |
| [BoxCastNonAlloc](Physics.BoxCastNonAlloc.md) | Cast the box along the direction, and store hits in the provided buffer. |
| [CapsuleCast](Physics.CapsuleCast.md) | Casts a capsule against all colliders in the Scene and returns detailed information on what was hit. |
| [CapsuleCastAll](Physics.CapsuleCastAll.md) | Like Physics.CapsuleCast, but this function will return all hits the capsule sweep intersects. |
| [CapsuleCastNonAlloc](Physics.CapsuleCastNonAlloc.md) | Casts a capsule against all colliders in the Scene and returns detailed information on what was hit into the buffer. |
| [CheckBox](Physics.CheckBox.md) | Check whether the given box overlaps with other colliders or not. |
| [CheckCapsule](Physics.CheckCapsule.md) | Checks if any colliders overlap a capsule-shaped volume in world space. |
| [CheckSphere](Physics.CheckSphere.md) | Returns true if there are any colliders overlapping the sphere defined by position and radius in world coordinates. |
| [ClosestPoint](Physics.ClosestPoint.md) | Returns a point on the given collider that is closest to the specified location. |
| [ComputePenetration](Physics.ComputePenetration.md) | Compute the minimal translation required to separate the given colliders apart at specified poses. |
| [GetIgnoreCollision](Physics.GetIgnoreCollision.md) | Checks whether the collision detection system will ignore all collisions/triggers between collider1 and collider2 or not. |
| [GetIgnoreLayerCollision](Physics.GetIgnoreLayerCollision.md) | Are collisions between layer1 and layer2 being ignored? |
| [IgnoreCollision](Physics.IgnoreCollision.md) | Makes the collision detection system ignore all collisions between collider1 and collider2. |
| [IgnoreLayerCollision](Physics.IgnoreLayerCollision.md) | Makes the collision detection system ignore all collisions between any collider in layer1 and any collider in layer2.Note that IgnoreLayerCollision will reset the trigger state of affected colliders, so you might receive OnTriggerExit and OnTriggerEnter messages in response to calling this. |
| [Linecast](Physics.Linecast.md) | Returns true if there is any collider intersecting the line between start and end. |
| [OverlapBox](Physics.OverlapBox.md) | Find all colliders touching or inside of the given box. |
| [OverlapBoxNonAlloc](Physics.OverlapBoxNonAlloc.md) | Find all colliders touching or inside of the given box, and store them into the buffer. |
| [OverlapCapsule](Physics.OverlapCapsule.md) | Check the given capsule against the physics world and return all overlapping colliders. |
| [OverlapCapsuleNonAlloc](Physics.OverlapCapsuleNonAlloc.md) | Check the given capsule against the physics world and return all overlapping colliders in the user-provided buffer. |
| [OverlapSphere](Physics.OverlapSphere.md) | Computes and stores colliders touching or inside the sphere. |
| [OverlapSphereNonAlloc](Physics.OverlapSphereNonAlloc.md) | Computes and stores colliders touching or inside the sphere into the provided buffer. |
| [Raycast](Physics.Raycast.md) | Casts a ray, from point origin, in direction direction, of length maxDistance, against all colliders in the Scene. |
| [RaycastAll](Physics.RaycastAll.md) | Casts a ray through the Scene and returns all hits. Note that order of the results is undefined. |
| [RaycastNonAlloc](Physics.RaycastNonAlloc.md) | Cast a ray through the Scene and store the hits into the buffer. |
| [RebuildBroadphaseRegions](Physics.RebuildBroadphaseRegions.md) | Rebuild the broadphase interest regions as well as set the world boundaries. |
| [Simulate](Physics.Simulate.md) | Simulate physics in the Scene. |
| [SphereCast](Physics.SphereCast.md) | Casts a sphere along a ray and returns detailed information on what was hit. |
| [SphereCastAll](Physics.SphereCastAll.md) | Like Physics.SphereCast, but this function will return all hits the sphere sweep intersects. |
| [SphereCastNonAlloc](Physics.SphereCastNonAlloc.md) | Cast sphere along the direction and store the results into buffer. |
| [SyncTransforms](Physics.SyncTransforms.md) | Apply Transform changes to the physics engine. |

### Events

| Event | Description |
| --- | --- |
| [ContactEvent](Physics.ContactEvent.md) | Subscribe to this event to read all collisions that occurred during the physics simulation step. |
| [ContactModifyEvent](Physics.ContactModifyEvent.md) | Subscribe to this event to be able to customize the collision response for contact pairs. |
| [ContactModifyEventCCD](Physics.ContactModifyEventCCD.md) | Subscribe to this event to be able to customize the collision response of CCD generated contact pairs. |

### Delegates

| Delegate | Description |
| --- | --- |
| [ContactEventDelegate](Physics.ContactEventDelegate.md) |  |
