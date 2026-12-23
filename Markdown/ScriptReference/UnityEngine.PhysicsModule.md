---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.PhysicsModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.PhysicsModule.html"
source_sha256: 683506d6425f83745d339164c9c16925c8e4dab6502c0555f15719748178d4e1
---

# UnityEngine.PhysicsModule

## Declaration

```csharp

```

### Description

The Physics module implements 3D physics in Unity.

### Classes

| Class | Description |
| --- | --- |
| [ArticulationBody](ArticulationBody.md) | A body that forms part of a Physics articulation. |
| [BoxCollider](BoxCollider.md) | A box-shaped primitive collider. |
| [CapsuleCollider](CapsuleCollider.md) | A capsule-shaped primitive collider. |
| [CharacterController](CharacterController.md) | A CharacterController allows you to easily do movement constrained by collisions without having to deal with a rigidbody. |
| [CharacterJoint](CharacterJoint.md) | Character Joints are mainly used for Ragdoll effects. |
| [Collider](Collider.md) | A base class of all colliders. |
| [Collision](Collision.md) | Describes a collision. |
| [ConfigurableJoint](ConfigurableJoint.md) | The configurable joint is an extremely flexible joint giving you complete control over rotation and linear motion. |
| [ConstantForce](ConstantForce.md) | A force applied constantly. |
| [ControllerColliderHit](ControllerColliderHit.md) | ControllerColliderHit is used by CharacterController.OnControllerColliderHit to give detailed information about the collision and how to deal with it. |
| [FixedJoint](FixedJoint.md) | The Fixed joint groups together 2 rigidbodies, making them stick together in their bound position. |
| [HingeJoint](HingeJoint.md) | The HingeJoint groups together 2 rigid bodies, constraining them to move like connected by a hinge. |
| [ImmediatePhysics](LowLevelPhysics.ImmediatePhysics.md) | This class contains methods to run the immediate simulation steps. |
| [Joint](Joint.md) | Joint is the base class for all joints. |
| [MeshCollider](MeshCollider.md) | A Collider that takes a Mesh asset and builds its collision shape based on it. |
| [Physics](Physics.md) | Global physics properties and helper methods. |
| [PhysicsMaterial](PhysicsMaterial.md) | Physics material describes how to handle colliding objects (friction, bounciness). |
| [PhysicsSceneExtensions](PhysicsSceneExtensions.md) | Scene extensions to access the underlying physics scene. |
| [Rigidbody](Rigidbody.md) | Control of an object's position through physics simulation. |
| [SphereCollider](SphereCollider.md) | A sphere-shaped primitive collider. |
| [SpringJoint](SpringJoint.md) | The spring joint ties together 2 rigid bodies, spring forces will be automatically applied to keep the object at the given distance. |

### Structs

| Struct | Description |
| --- | --- |
| [ArticulationDrive](ArticulationDrive.md) | Drive applies forces and torques to the connected bodies. |
| [ArticulationJacobian](ArticulationJacobian.md) | The floating point dense Jacobian matrix of the articulation body hierarchy. |
| [ArticulationReducedSpace](ArticulationReducedSpace.md) | Coordinates in reduced space. |
| [BoxcastCommand](BoxcastCommand.md) | Use this struct to set up a box cast command to be performed asynchronously during a job. |
| [BoxGeometry](LowLevelPhysics.BoxGeometry.md) | Contains the basic geometric shape of a box. |
| [CapsulecastCommand](CapsulecastCommand.md) | Use this struct to set up a capsule cast command that is performed asynchronously during a job. |
| [CapsuleGeometry](LowLevelPhysics.CapsuleGeometry.md) | Contains the basic geometric shape of a capsule. |
| [ClosestPointCommand](ClosestPointCommand.md) | Struct used to set up a closest point command to be performed asynchronously during a job.When you use this struct to schedule a batch of closest commands, they are performed asynchronously and in parallel to each other. The results of the closest points are written to the results buffer. Because the results are written asynchronously, the results buffer cannot be accessed until the job has been completed.The result for a command at index N in the command buffer is stored at index N in the results buffer. |
| [ColliderHit](ColliderHit.md) | Struct used to retrieve information from an Overlap batch query. |
| [ContactPair](ContactPair.md) | A pair of Colliders that belong to the bodies in the parent ContactPairHeader struct. |
| [ContactPairHeader](ContactPairHeader.md) | A header struct which contains colliding bodies. |
| [ContactPairPoint](ContactPairPoint.md) | A readonly struct describing a contact point between two Colliders. |
| [ContactPoint](ContactPoint.md) | Describes a contact point where the collision occurs. |
| [ConvexMeshGeometry](LowLevelPhysics.ConvexMeshGeometry.md) | Contains the basic geometric shape of a convex mesh. |
| [GeometryHolder](LowLevelPhysics.GeometryHolder.md) | Holds the basic information of a geometric shape and its type. |
| [ImmediateContact](LowLevelPhysics.ImmediateContact.md) | Describes a contact where two shapes collide. |
| [ImmediateTransform](LowLevelPhysics.ImmediateTransform.md) | A transform, containing a position and rotation. |
| [JointDrive](JointDrive.md) | How the joint's movement will behave along its local X axis. |
| [JointLimits](JointLimits.md) | JointLimits is used by the HingeJoint to limit the joints angle. |
| [JointMotor](JointMotor.md) | The JointMotor is used to motorize a joint. |
| [JointSpring](JointSpring.md) | JointSpring is used add a spring force to HingeJoint and PhysicsMaterial. |
| [ModifiableContactPair](ModifiableContactPair.md) | A light-weight proxy that allows to access the contact buffers directly. |
| [ModifiableMassProperties](ModifiableMassProperties.md) | Mass-related modifiable properties of a contact pair. |
| [OverlapBoxCommand](OverlapBoxCommand.md) | Struct used to set up an overlap box command to be performed asynchronously during a job. |
| [OverlapCapsuleCommand](OverlapCapsuleCommand.md) | Struct used to set up an overlap capsule command to be performed asynchronously during a job. |
| [OverlapSphereCommand](OverlapSphereCommand.md) | Struct used to setup an overlap sphere command to be performed asynchronously during a job. |
| [PhysicsScene](PhysicsScene.md) | Represents a single instance of a 3D physics Scene. |
| [QueryParameters](QueryParameters.md) | Creates a struct to set up parameters for batch queries: RaycastCommand, BoxcastCommand, CapsulecastCommand, SpherecastCommand. |
| [RaycastCommand](RaycastCommand.md) | Struct used to set up a raycast command to be performed asynchronously during a job. |
| [RaycastHit](RaycastHit.md) | Structure used to get information back from a raycast. |
| [SoftJointLimit](SoftJointLimit.md) | The limits defined by the CharacterJoint. |
| [SoftJointLimitSpring](SoftJointLimitSpring.md) | The configuration of the spring attached to the joint's limits: linear and angular. Used by CharacterJoint and ConfigurableJoint. |
| [SpherecastCommand](SpherecastCommand.md) | Use this struct to set up a sphere cast command that is performed asynchronously during a job. |
| [SphereGeometry](LowLevelPhysics.SphereGeometry.md) | Contains the basic geometric shape of a sphere. |
| [TerrainGeometry](LowLevelPhysics.TerrainGeometry.md) | Contains the geometric shape of a Terrain collider. |
| [TriangleMeshGeometry](LowLevelPhysics.TriangleMeshGeometry.md) | Contains the basic geometric shape of a non-convex mesh (sometimes known as a triangle mesh). |
| [WheelFrictionCurve](WheelFrictionCurve.md) | WheelFrictionCurve is used by the WheelCollider to describe friction properties of the wheel tire. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [ArticulationDofLock](ArticulationDofLock.md) | The lock type applied to a particular degree of freedom of an articulation body. |
| [ArticulationDriveAxis](ArticulationDriveAxis.md) | An axis of a drive of an ArticulationBody. |
| [ArticulationDriveType](ArticulationDriveType.md) | The drive type applied to a particular drive of an ArticulationBody. |
| [ArticulationJointType](ArticulationJointType.md) | The type of the joint that restricts movement of the two connected articulation bodies. |
| [CollisionDetectionMode](CollisionDetectionMode.md) | The collision detection mode constants used for Rigidbody.collisionDetectionMode. |
| [CollisionFlags](CollisionFlags.md) | CollisionFlags is a bitmask returned by CharacterController.Move. |
| [ConfigurableJointMotion](ConfigurableJointMotion.md) | Constrains movement for a ConfigurableJoint along the 6 axes. |
| [ForceMode](ForceMode.md) | Use ForceMode to specify how to apply a force using Rigidbody.AddForce or ArticulationBody.AddForce. |
| [GeometryType](LowLevelPhysics.GeometryType.md) | The set of basic geometry shape types that can exist. |
| [JointProjectionMode](JointProjectionMode.md) | Determines how to snap physics joints back to its constrained position when it drifts off too much. |
| [MeshColliderCookingOptions](MeshColliderCookingOptions.md) | Cooking options that are available with MeshCollider. |
| [PhysicsMaterialCombine](PhysicsMaterialCombine.md) | Describes how physics materials of the colliding objects are combined.The friction force as well as the residual bounce impulse are applied symmetrically to both of the colliders in contact, so each pair of overlapping colliders must have a single set of friction and bouciness settings. However, one can set arbitrary physics materials to any colliders. For that particular reason, there is a mechanism that allows the combination of two different sets of properties that correspond to each of the colliders in contact into one set to be used in the solver.Specifying Average, Maximum, Minimum or Multiply as the physics material combine mode, you directly set the function that is used to combine the settings corresponding to the two overlapping colliders into one set of settings that can be used to apply the material effect.Note that there is a special case when the two overlapping colliders have physics materials with different combine modes set. In this particular case, the function that has the highest priority is used. The priority order is as follows: Average < Minimum < Multiply < Maximum. For example, if one material has Average set but the other one has Maximum, then the combine function to be used is Maximum, since it has higher priority. |
| [QueryTriggerInteraction](QueryTriggerInteraction.md) | Overrides the global Physics.queriesHitTriggers. |
| [RigidbodyConstraints](RigidbodyConstraints.md) | Use these flags to constrain motion of Rigidbodies. |
| [RigidbodyInterpolation](RigidbodyInterpolation.md) | Rigidbody interpolation mode. |
| [RotationDriveMode](RotationDriveMode.md) | Control ConfigurableJoint's rotation with either X & YZ or Slerp Drive. |
| [SimulationMode](SimulationMode.md) | A selection of modes that control when Unity executes the physics simulation. |
| [SimulationOption](SimulationOption.md) | An enumerator that specifies physics simulation options. |
| [SimulationStage](SimulationStage.md) | A flag enum to determine which simulation stages to run. |
