---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.html"
source_sha256: 5144ffabe15c5ffc5983d53992293071ad2f78674846f60812e2c455f5d32771
---

# Physics2D

class in
UnityEngine

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Provides utilities and global settings to manage and simulate 2D physics interactions, such as collision detection and raycasting.

The Physics2D class provides tools and global settings for simulating 2D physics interactions, such as collision detection and raycasting. It is crucial for integrating realistic physics behaviors in 2D games, such as platformers and puzzle games.  
  
To use Physics2D, set up your GameObjects with [Collider2D](Collider2D.md)-based, and [Rigidbody2D](Rigidbody2D.md) components if required, and ensure proper configuration of layers and tags for collision detection and raycasting. Be mindful of potential performance impacts when using physics in complex scenes. Common issues may arise from incorrect setup of [Collider2D](Collider2D.md)-based or [Rigidbody2D](Rigidbody2D.md) components, so understanding the order of physics updates and force application is important for troubleshooting.

### Static Properties

| Property | Description |
| --- | --- |
| [AllLayers](Physics2D.AllLayers.md) | Layer mask constant that includes all layers. |
| [angularSleepTolerance](Physics2D-angularSleepTolerance.md) | A Rigidbody cannot sleep if its angular velocity is above this tolerance threshold. |
| [baumgarteScale](Physics2D-baumgarteScale.md) | The scale factor that controls how fast overlaps are resolved. |
| [baumgarteTOIScale](Physics2D-baumgarteTOIScale.md) | The scale factor that controls how fast TOI overlaps are resolved. |
| [bounceThreshold](Physics2D-bounceThreshold.md) | Any collisions with a relative linear velocity below this threshold will be treated as inelastic so no bounce will occur. |
| [callbacksOnDisable](Physics2D-callbacksOnDisable.md) | Use this to control whether or not the appropriate OnCollisionExit2D or OnTriggerExit2D callbacks should be called when a Collider2D is disabled. |
| [contactThreshold](Physics2D-contactThreshold.md) | A threshold below which a contact is automatically disabled. |
| [defaultContactOffset](Physics2D-defaultContactOffset.md) | The default contact offset of the newly created Colliders. |
| [defaultPhysicsScene](Physics2D-defaultPhysicsScene.md) | The PhysicsScene2D automatically created when Unity starts. |
| [DefaultRaycastLayers](Physics2D.DefaultRaycastLayers.md) | Layer mask constant that includes all layers participating in raycasts by default. |
| [gravity](Physics2D-gravity.md) | Acceleration due to gravity. |
| [IgnoreRaycastLayer](Physics2D.IgnoreRaycastLayer.md) | Layer mask constant for the default layer that ignores raycasts. |
| [jobOptions](Physics2D-jobOptions.md) | A set of options that control how physics operates when using the job system to multithread the physics simulation. |
| [linearSleepTolerance](Physics2D-linearSleepTolerance.md) | A rigid-body cannot sleep if its linear velocity is above this tolerance. |
| [maxAngularCorrection](Physics2D-maxAngularCorrection.md) | The maximum angular position correction used when solving constraints. This helps to prevent overshoot. |
| [maxLinearCorrection](Physics2D-maxLinearCorrection.md) | The maximum linear position correction used when solving constraints. This helps to prevent overshoot. |
| [MaxPolygonShapeVertices](Physics2D.MaxPolygonShapeVertices.md) | The maximum number of vertices allowed per primitive polygon shape type (PhysicsShapeType2D.Polygon). (Read Only) |
| [maxRotationSpeed](Physics2D-maxRotationSpeed.md) | The maximum angular speed of a rigid-body per physics update. Increasing this can cause numerical problems. |
| [maxSubStepCount](Physics2D-maxSubStepCount.md) | The maximum number of simulation sub-steps allowed per-frame when simulation sub-stepping is enabled. |
| [maxTranslationSpeed](Physics2D-maxTranslationSpeed.md) | The maximum linear speed of a rigid-body per physics update. Increasing this can cause numerical problems. |
| [minSubStepFPS](Physics2D-minSubStepFPS.md) | The minimum FPS allowed for a simulation step before sub-stepping will be used. |
| [positionIterations](Physics2D-positionIterations.md) | The number of iterations of the physics solver when considering objects' positions. |
| [queriesHitTriggers](Physics2D-queriesHitTriggers.md) | Do raycasts detect Colliders configured as triggers? |
| [queriesStartInColliders](Physics2D-queriesStartInColliders.md) | Set the raycasts or linecasts that start inside Colliders to detect or not detect those Colliders. |
| [reuseCollisionCallbacks](Physics2D-reuseCollisionCallbacks.md) | Determines whether the garbage collector should reuse only a single instance of a Collision2D type for all collision callbacks. |
| [simulationLayers](Physics2D-simulationLayers.md) | The Rigidbody2D and Collider2D layers to simulate. |
| [simulationMode](Physics2D-simulationMode.md) | Controls when Unity executes the 2D physics simulation. |
| [timeToSleep](Physics2D-timeToSleep.md) | The time in seconds that a rigid-body must be still before it will go to sleep. |
| [useSubStepContacts](Physics2D-useSubStepContacts.md) | Whether to calculate contacts for all simulation sub-steps or only the first sub-step. |
| [useSubStepping](Physics2D-useSubStepping.md) | Whether to use simulation sub-stepping during a simulation step. |
| [velocityIterations](Physics2D-velocityIterations.md) | The number of iterations of the physics solver when considering objects' velocities. |

### Static Methods

| Method | Description |
| --- | --- |
| [BoxCast](Physics2D.BoxCast.md) | Casts a box against Colliders in the Scene, returning the first Collider to contact with it. |
| [BoxCastAll](Physics2D.BoxCastAll.md) | Casts a box against Colliders in the Scene, returning all Colliders that contact with it. |
| [CapsuleCast](Physics2D.CapsuleCast.md) | Casts a capsule against Colliders in the Scene, returning the first Collider to contact with it. |
| [CapsuleCastAll](Physics2D.CapsuleCastAll.md) | Casts a capsule against Colliders in the Scene, returning all Colliders that contact with it. |
| [CircleCast](Physics2D.CircleCast.md) | Casts a circle against Colliders in the Scene, returning the first Collider to contact with it. |
| [CircleCastAll](Physics2D.CircleCastAll.md) | Casts a circle against Colliders in the Scene, returning all Colliders that contact with it. |
| [ClosestPoint](Physics2D.ClosestPoint.md) | Returns a point on the perimeter of the Collider that is closest to the specified position. |
| [Distance](Physics2D.Distance.md) | Calculates the minimum distance between two Colliders. |
| [GetContacts](Physics2D.GetContacts.md) | Retrieves all Colliders in contact with the Collider. |
| [GetIgnoreCollision](Physics2D.GetIgnoreCollision.md) | Checks whether the collision detection system will ignore all collisions/triggers between collider1 and collider2 or not. |
| [GetIgnoreLayerCollision](Physics2D.GetIgnoreLayerCollision.md) | Checks whether collisions between the specified layers be ignored or not. |
| [GetLayerCollisionMask](Physics2D.GetLayerCollisionMask.md) | Get the collision layer mask that indicates which layer(s) the specified layer can collide with. |
| [GetRayIntersection](Physics2D.GetRayIntersection.md) | Cast a 3D ray against the 2D Colliders in the Scene. |
| [GetRayIntersectionAll](Physics2D.GetRayIntersectionAll.md) | Cast a 3D ray against the 2D Colliders in the Scene. |
| [IgnoreCollision](Physics2D.IgnoreCollision.md) | Makes the collision detection system ignore all collisions/triggers between collider1 and collider2. |
| [IgnoreLayerCollision](Physics2D.IgnoreLayerCollision.md) | Choose whether to detect or ignore collisions between a specified pair of layers. |
| [IsTouching](Physics2D.IsTouching.md) | Checks whether the passed Colliders are in contact or not. |
| [IsTouchingLayers](Physics2D.IsTouchingLayers.md) | Checks whether the Collider is touching any Colliders on the specified layerMask or not. |
| [Linecast](Physics2D.Linecast.md) | Casts a line segment against Colliders in the Scene. |
| [LinecastAll](Physics2D.LinecastAll.md) | Casts a line against Colliders in the Scene. |
| [OverlapArea](Physics2D.OverlapArea.md) | Checks if a Collider falls within a rectangular area. |
| [OverlapAreaAll](Physics2D.OverlapAreaAll.md) | Get a list of all Colliders that fall within a rectangular area. |
| [OverlapBox](Physics2D.OverlapBox.md) | Checks if a Collider falls within a box area. |
| [OverlapBoxAll](Physics2D.OverlapBoxAll.md) | Get a list of all Colliders that fall within a box area. |
| [OverlapCapsule](Physics2D.OverlapCapsule.md) | Checks if a Collider falls within a capsule area. |
| [OverlapCapsuleAll](Physics2D.OverlapCapsuleAll.md) | Get a list of all Colliders that fall within a capsule area. |
| [OverlapCircle](Physics2D.OverlapCircle.md) | Checks if a Collider falls within a circular area. |
| [OverlapCircleAll](Physics2D.OverlapCircleAll.md) | Get a list of all Colliders that fall within a circular area. |
| [OverlapCollider](Physics2D.OverlapCollider.md) | Gets a list of all Colliders that overlap the given Collider. |
| [OverlapPoint](Physics2D.OverlapPoint.md) | Checks if a Collider overlaps a point in space. |
| [OverlapPointAll](Physics2D.OverlapPointAll.md) | Get a list of all Colliders that overlap a point in space. |
| [Raycast](Physics2D.Raycast.md) | Casts a ray against Colliders in the Scene. |
| [RaycastAll](Physics2D.RaycastAll.md) | Casts a ray against Colliders in the Scene, returning all Colliders that contact with it. |
| [SetLayerCollisionMask](Physics2D.SetLayerCollisionMask.md) | Set the collision layer mask that indicates which layer(s) the specified layer can collide with. |
| [Simulate](Physics2D.Simulate.md) | Simulate physics in the default physics scene. |
| [SyncTransforms](Physics2D.SyncTransforms.md) | Synchronizes. |
