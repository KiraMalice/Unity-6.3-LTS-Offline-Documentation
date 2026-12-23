---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.html"
source_sha256: e7a348651274c00106b91bb7a6fcd3194715713e6159900f3cd0a7a8ba4e6278
---

# PhysicsBody

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A body is contained within a world and has 3 degrees-of-freedom, two for position and one for rotation.
A body can have forces, torques and impulses applied to it.
A body has three distinct types:

- Static: This type of body does not move under simulation and behaves as if it has infinite mass, essentially an immovable object. Static bodies never interact with other Static or Kinematic bodies.
- Dynamic: This type of body is fully simulated and moves according to forces and torques applied to its linear/angular velocities. It can interact with all other body types. It always has finite, non-zero mass.
- Kinematic: This type of body moves under simulation and moves according to its linear/angular velocities and never uses forces or torques. It only interacts with Dynamic body types. It behaves as if it has infinite mass.

A body is automatically destroyed when the world it is in is destroyed. A body cannot exist outside a world.

### Properties

| Property | Description |
| --- | --- |
| [angularDamping](LowLevelPhysics2D.PhysicsBody-angularDamping.md) | The angular damping of the body. This will reduce the angular velocity over time. See PhysicsBody.angularVelocity. |
| [angularVelocity](LowLevelPhysics2D.PhysicsBody-angularVelocity.md) | The angular velocity of the body. |
| [awake](LowLevelPhysics2D.PhysicsBody-awake.md) | The awake state of the body. |
| [callbackTarget](LowLevelPhysics2D.PhysicsBody-callbackTarget.md) | Get/Set the System.Object that event callbacks for this body will be sent to. Care should be taken with any System.Object assigned as a callback target that isn't a UnityEngine.Object as this assignment will not in itself keep the object alive and can be garbage collected. To avoid this, you should have at least a single reference to the object in your code. This includes the following events: - A BodyUpdateEvent with call IBodyUpdateCallback. |
| [collisionThreshold](LowLevelPhysics2D.PhysicsBody-collisionThreshold.md) | A threshold used to control when continuous collision detection is used when a body moves. The value is used to compare the body linear velocity movement against the extents of all the shapes added to the body scaled by this threshold. If the movement exceeds the extents scaled by the threshold then continuous collision detection is used to stop tunneling. Lower values reduce the distance the body must move before continuous collision detection is used and can have a considerable impact on performance! Higher values increase the distance the body must move before continuous collision detection is used. Too low a threshold will result in continuous collision detection being used more often therefore affecting performance so this should be limited to specific bodies only. The default threshold is 0.5 which equates to half the total shape extents. The threshold is clamped to a range of 0.0 to 1.0 with 0.0 meaning continuous collision detection will always be used. |
| [constraints](LowLevelPhysics2D.PhysicsBody-constraints.md) | Get/Set the degrees of freedom constraints (locks) for the body of Linear X, Linear Y and Rotation Z. |
| [definition](LowLevelPhysics2D.PhysicsBody-definition.md) | Get/Set a body definition by accessing all of its current properties. This is provided as convenience only and should not be used when performance is important as all the properties defined in the definition are accessed sequentially. You should try to only use the specific properties you need rather than using this feature. |
| [enabled](LowLevelPhysics2D.PhysicsBody-enabled.md) | The enabled state of the body. If false, the body and anything attached to it will not participate in the simulation. |
| [fastCollisionsAllowed](LowLevelPhysics2D.PhysicsBody-fastCollisionsAllowed.md) | Treat this body as high speed object that performs continuous collision detection against dynamic and kinematic bodies, but not other high speed bodies. Fast collision bodies should be used sparingly. They are not a solution for general dynamic-versus-dynamic continuous collision. |
| [fastRotationAllowed](LowLevelPhysics2D.PhysicsBody-fastRotationAllowed.md) | This allows this body to bypass rotational speed limits. This should only be used for circular objects, such as wheels, balls etc. |
| [gravityScale](LowLevelPhysics2D.PhysicsBody-gravityScale.md) | Scales the world gravity that is applied to this body. Setting the gravity scale to zero stops any gravity being applied. Likewise, a negative value inverts gravity. See PhysicsWorld.gravity. |
| [isOwned](LowLevelPhysics2D.PhysicsBody-isOwned.md) | Get if the body is owned. See PhysicsBody.SetOwner. |
| [isValid](LowLevelPhysics2D.PhysicsBody-isValid.md) | Checks if a body is valid. |
| [jointCount](LowLevelPhysics2D.PhysicsBody-jointCount.md) | Get the number of joints attached to this body. Use PhysicsBody.GetJoints to retrieve the joints. |
| [linearDamping](LowLevelPhysics2D.PhysicsBody-linearDamping.md) | The linear damping of the body. This will reduce the linear velocity over time. See PhysicsBody.linearVelocity. |
| [linearVelocity](LowLevelPhysics2D.PhysicsBody-linearVelocity.md) | The linear velocity of the body. |
| [localCenterOfMass](LowLevelPhysics2D.PhysicsBody-localCenterOfMass.md) | The center of mass position of the body in local space. This can be accessed as a union of PhysicsBody.mass, PhysicsBody.rotationalInertia and PhysicsBody.localCenterOfMass using PhysicsBody.massConfiguration. |
| [mass](LowLevelPhysics2D.PhysicsBody-mass.md) | The calculated mass of the body, usually in kilograms. This can be accessed as a union of PhysicsBody.mass, PhysicsBody.rotationalInertia and PhysicsBody.localCenterOfMass using PhysicsBody.massConfiguration. |
| [massConfiguration](LowLevelPhysics2D.PhysicsBody-massConfiguration.md) | The body mass configuration comprised of the PhysicsBody.mass, PhysicsBody.rotationalInertia and PhysicsBody.localCenterOfMass. Normally this is computed automatically as each PhysicsShape is added, removed or changed on a body. This will automatically change if the body type changes, for instance, a Static or Kinematic body always have zero mass and rotational inertia. The individual properties of the PhysicsBody.massConfiguration and be accessed using PhysicsBody.mass, PhysicsBody.rotationalInertia and PhysicsBody.localCenterOfMass. The MassConfiguration will be overwritten when setting this property or if PhysicsBody.ApplyMassFromShapes is called or when adding, removing or changing PhysicsShape with PhysicsShapeDefinition.startMassUpdate enabled. |
| [ownerUserData](LowLevelPhysics2D.PhysicsBody-ownerUserData.md) | Get PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [position](LowLevelPhysics2D.PhysicsBody-position.md) | The position of the body in the world. |
| [rotation](LowLevelPhysics2D.PhysicsBody-rotation.md) | The rotation of the body. |
| [rotationalInertia](LowLevelPhysics2D.PhysicsBody-rotationalInertia.md) | The rotational inertia of the body, usually in kg\*m^2. This can be accessed as a union of PhysicsBody.mass, PhysicsBody.rotationalInertia and PhysicsBody.localCenterOfMass using PhysicsBody.massConfiguration. |
| [shapeCount](LowLevelPhysics2D.PhysicsBody-shapeCount.md) | Get the number of shapes attached to this body. Use PhysicsBody.GetShapes to retrieve the shapes. |
| [sleepingAllowed](LowLevelPhysics2D.PhysicsBody-sleepingAllowed.md) | The sleeping ability of the body. If false, the body will never sleep and will be woken up. See PhysicsBody.awake. |
| [sleepThreshold](LowLevelPhysics2D.PhysicsBody-sleepThreshold.md) | The threshold below which the body will sleep, in meters/sec. |
| [transform](LowLevelPhysics2D.PhysicsBody-transform.md) | The full transform of the body composed of position and rotation. |
| [transformObject](LowLevelPhysics2D.PhysicsBody-transformObject.md) | Get/Set the transform object associated with the body. This can be used as a write transform and/or as a hint for debug drawing. See PhysicsBody.transformWriteMode. |
| [transformWriteMode](LowLevelPhysics2D.PhysicsBody-transformWriteMode.md) | Get/Set how the PhysicsBody.transformObject should be written to after the simulation has completed. Transform write will only occur if it is enabled on the world using PhysicsWorld.transformWriteMode. |
| [type](LowLevelPhysics2D.PhysicsBody-type.md) | A body is one of these three body types, Dynamic, Kinematic or Static, each of which determines how the body behaves in the simulation. |
| [userData](LowLevelPhysics2D.PhysicsBody-userData.md) | Get/Set PhysicsUserData that can be used for any purpose. The physics system doesn't use this data, it is entirely for custom use. |
| [world](LowLevelPhysics2D.PhysicsBody-world.md) | Get the world the body is attached to. |
| [worldCenterOfMass](LowLevelPhysics2D.PhysicsBody-worldCenterOfMass.md) | Get the center of mass position of the body in world space. This can be accessed as a union of PhysicsBody.mass, PhysicsBody.rotationalInertia and PhysicsBody.localCenterOfMass using PhysicsBody.massConfiguration. |

### Public Methods

| Method | Description |
| --- | --- |
| [ApplyAngularImpulse](LowLevelPhysics2D.PhysicsBody.ApplyAngularImpulse.md) | Apply an angular impulse. This should be used for one-shot impulses. If you need a steady torque, use a torque instead, which will work better with the sub-stepping solver. |
| [ApplyForce](LowLevelPhysics2D.PhysicsBody.ApplyForce.md) | Apply a force at a world point. If the force is not applied at the center of mass, it will generate a torque and affect the angular velocity. |
| [ApplyForceToCenter](LowLevelPhysics2D.PhysicsBody.ApplyForceToCenter.md) | Apply a force to the center of mass. |
| [ApplyLinearImpulse](LowLevelPhysics2D.PhysicsBody.ApplyLinearImpulse.md) | Apply an impulse at a point. This immediately modifies the velocity and also modifies the angular velocity if the point of application is not at the center of mass. This should be used for one-shot impulses. If you need a steady force, use a force instead, which will work better with the sub-stepping solver. |
| [ApplyLinearImpulseToCenter](LowLevelPhysics2D.PhysicsBody.ApplyLinearImpulseToCenter.md) | Apply an impulse to the center of mass. This immediately modifies the velocity. This should be used for one-shot impulses. If you need a steady force, use a force instead, which will work better with the sub-stepping solver. |
| [ApplyMassFromShapes](LowLevelPhysics2D.PhysicsBody.ApplyMassFromShapes.md) | Typically a body will automatically calculate the MassConfiguration using all the attached shapes. The MassConfiguration is automatically updated whenever a PhysicsShape is added, removed or modified. When adding many shapes to a body, you can choose to stop this automatic calculation, therefore improving performance, by disabling PhysicsShapeDefinition.startMassUpdate for each shape being added to the body. This call will result in the MassConfiguration being calculated using the currently added PhysicsShape so is typically called after many shapes are added if they have PhysicsShapeDefinition.startMassUpdate disabled. Alternately, if you wish to assign your own MassConfiguration then disabling the automatic calculation also makes sense. In either case, you must call this method or set PhysicsBody.massConfiguration before any simulation step occurs otherwise the PhysicsBody will exhibit unstable collision behaviour. The MassConfiguration will be overwritten when calling PhysicsBody.ApplyMassFromShapes, if PhysicsBody.massConfiguration is set or when adding, removing or changing PhysicsShape with PhysicsShapeDefinition.startMassUpdate enabled. |
| [ApplyTorque](LowLevelPhysics2D.PhysicsBody.ApplyTorque.md) | Apply a torque. This affects the angular velocity without affecting the linear velocity. |
| [ClearForces](LowLevelPhysics2D.PhysicsBody.ClearForces.md) | Clear any user forces that have been applied to this body. Forces on a body are automatically cleared when a simulation step completes, however under some circumstances it may be desirable to clear the forces explicitly. |
| [CreateChain](LowLevelPhysics2D.PhysicsBody.CreateChain.md) | Create a Chain attached to this body. |
| [CreateShape](LowLevelPhysics2D.PhysicsBody.CreateShape.md) | Create a Circle shape, using its default definition, attached to this body. |
| [CreateShapeBatch](LowLevelPhysics2D.PhysicsBody.CreateShapeBatch.md) | Create a batch of Circle shapes attached to this body. |
| [Destroy](LowLevelPhysics2D.PhysicsBody.Destroy.md) | Destroy a body, destroying all attached PhysicsShape and PhysicsJoint. If the object is owned with PhysicsBody.SetOwner then you must provide the owner key it returned. Failing to do so will return a warning and the body will not be destroyed. |
| [Draw](LowLevelPhysics2D.PhysicsBody.Draw.md) | Draw a body that visually represents its current state in the world. This is only used in the Unity Editor or in a Development Player. |
| [GetAABB](LowLevelPhysics2D.PhysicsBody.GetAABB.md) | Get the world AABB that bounds all the shapes attached to this body. If there are no shapes attached to the body then the returned AABB is empty and centered on the body origin. |
| [GetContacts](LowLevelPhysics2D.PhysicsBody.GetContacts.md) | Get all the touching contacts this body is currently participating in. Speculative collision is used so some contact points may be separated, a property available in the provided contact manifold. |
| [GetJoints](LowLevelPhysics2D.PhysicsBody.GetJoints.md) | Get the joints attached to this body. |
| [GetLocalPoint](LowLevelPhysics2D.PhysicsBody.GetLocalPoint.md) | Gets a local point relative to the body given a world point. |
| [GetLocalPointVelocity](LowLevelPhysics2D.PhysicsBody.GetLocalPointVelocity.md) | Get the linear velocity of a local point attached to a body. Usually in meters per second. |
| [GetLocalVector](LowLevelPhysics2D.PhysicsBody.GetLocalVector.md) | Gets a local vector on a body given a world vector. |
| [GetOwner](LowLevelPhysics2D.PhysicsBody.GetOwner.md) | Get the owner object associated with this body as specified using PhysicsBody.SetOwner. |
| [GetPositionAndRotation3D](LowLevelPhysics2D.PhysicsBody.GetPositionAndRotation3D.md) | Get the full 3D position and rotation of the body given the specified TransformWriteMode and TransformPlane. Usually both the write-mode and transform-plane of the world the body is in would be used. This can only be called when a PhysicsBody.transformObject is assigned. Without this, an exception is thrown. See PhysicsWorld.transformWriteMode and PhysicsWorld.transformPlane. |
| [GetShapes](LowLevelPhysics2D.PhysicsBody.GetShapes.md) | Get the shapes attached to this body. |
| [GetWorldPoint](LowLevelPhysics2D.PhysicsBody.GetWorldPoint.md) | Gets a world point transformed from a local point relative to the body. |
| [GetWorldPointVelocity](LowLevelPhysics2D.PhysicsBody.GetWorldPointVelocity.md) | Get the linear velocity of a world point attached to a body. Usually in meters per second. |
| [GetWorldVector](LowLevelPhysics2D.PhysicsBody.GetWorldVector.md) | Gets a world vector transformed from a local vector relative to the body. |
| [SetAndWriteTransform](LowLevelPhysics2D.PhysicsBody.SetAndWriteTransform.md) | Set the full transform of the body composed of position and rotation and also write to the associated PhysicsBody.transformObject. The PhysicsBody.transformObject won't be written to if it isn't assigned or the PhysicsWorld.transformWriteMode are off. The body will always be updated however. See PhysicsBody.transformObject. |
| [SetContactEvents](LowLevelPhysics2D.PhysicsBody.SetContactEvents.md) | Enable/disable contact events on all shapes attached to the body. See PhysicsShape.contactEvents. |
| [SetHitEvents](LowLevelPhysics2D.PhysicsBody.SetHitEvents.md) | Enable/disable hit events on all shapes attached to the body. See PhysicsShape.hitEvents. |
| [SetOwner](LowLevelPhysics2D.PhysicsBody.SetOwner.md) | Set the (optional) owner object associated with this body and return an owner key that must be specified when destroying the body with PhysicsBody.Destroy. The physics system provides access to all objects, including the ability to destroy them so this feature can be used to stop accidental destruction of objects that are owned by other objects. You can only set the owner once, multiple attempts will produce a warning. The lifetime of the specified owner object is not linked to this body i.e. this body will still be owned by the owner object, even if it is destroyed. It is also valid to not specify an owner object (NULL) to simply gain an owner key however it can be useful, if simply for debugging purposes and discovery, to know which object is the owner. |
| [SetOwnerUserData](LowLevelPhysics2D.PhysicsBody.SetOwnerUserData.md) | Set PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [SetTransformTarget](LowLevelPhysics2D.PhysicsBody.SetTransformTarget.md) | Set the PhysicsBody.linearVelocity and PhysicsBody.angularVelocity to reach the specified transform in the specified time. The resultant transform will be closed by may not be exact. This is designed ideally for Kinematic bodies but will work with Dynamic bodies if nothing changes the assigned velocities. This will be ignored if the calculated PhysicsBody.linearVelocity and PhysicsBody.angularVelocity would be below the PhysicsBody.sleepThreshold. This will automatically wake the body if it is asleep. |
| [WakeTouching](LowLevelPhysics2D.PhysicsBody.WakeTouching.md) | Wake any bodies that are touching this body via their shapes. This also works for Static bodies. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](LowLevelPhysics2D.PhysicsBody.Create.md) | Create a body using PhysicsBodyDefinition.defaultDefinition in the specified world. |
| [CreateBatch](LowLevelPhysics2D.PhysicsBody.CreateBatch.md) | Create a batch of bodies in the specified world. |
| [DestroyBatch](LowLevelPhysics2D.PhysicsBody.DestroyBatch.md) | Destroy a batch of bodies, destroying all attached PhysicsShape and PhysicsJoint. Any invalid bodies will be ignored. Owned bodies will produce a warning and will not be destroyed (See PhysicsBody.SetOwner). |
| [SetBatchForce](LowLevelPhysics2D.PhysicsBody.SetBatchForce.md) | Apply a force for a batch of PhysicsBody using a span of BatchForce. If invalid values are passed to the batch, they will simply be ignored. For best performance, the bodies contained in the batch should all be part of the same PhysicsWorld. If the bodies in the batch are not contained in the same PhysicsWorld, the batch should be sorted by the PhysicsWorld the bodies are contained within. |
| [SetBatchImpulse](LowLevelPhysics2D.PhysicsBody.SetBatchImpulse.md) | Apply an impulse for a batch of PhysicsBody using a span of BatchImpulse. If invalid values are passed to the batch, they will simply be ignored. For best performance, the bodies contained in the batch should all be part of the same PhysicsWorld. If the bodies in the batch are not contained in the same PhysicsWorld, the batch should be sorted by the PhysicsWorld the bodies are contained within. |
| [SetBatchTransform](LowLevelPhysics2D.PhysicsBody.SetBatchTransform.md) | Set the transform for a batch of PhysicsBody using a span of BatchTransform. If invalid values are passed to the batch, they will simply be ignored. For best performance, the bodies contained in the batch should all be part of the same PhysicsWorld. If the bodies in the batch are not contained in the same PhysicsWorld, the batch should be sorted by the PhysicsWorld the bodies are contained within. |
| [SetBatchVelocity](LowLevelPhysics2D.PhysicsBody.SetBatchVelocity.md) | Set the velocity for a batch of PhysicsBody using a span of BatchVelocity. If invalid values are passed to the batch, they will simply be ignored. For best performance, the bodies contained in the batch should all be part of the same PhysicsWorld. If the bodies in the batch are not contained in the same PhysicsWorld, the batch should be sorted by the PhysicsWorld the bodies are contained within. |
