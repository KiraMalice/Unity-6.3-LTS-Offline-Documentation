---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.html"
source_sha256: 7d262eb23b86683d71ccfe5c2a3799dbf6dc57b523c7902f7a5b0c7521ea2f61
---

# Rigidbody

class in
UnityEngine

/

Inherits from:[Component](Component.md)

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp

```

### Description

Control of an object's position through physics simulation.

Adding a Rigidbody component to an object will put its motion under the control of Unity's physics engine. Even without adding any code, a Rigidbody object will be pulled downward by gravity and will react to collisions with incoming objects if the right [Collider](Collider.md) component is also present.  
  
The Rigidbody also has a scripting API that lets you apply forces to the object and control it in a physically realistic way. For example, a car's behaviour can be specified in terms of the forces applied by the wheels. Given this information, the physics engine can handle most other aspects of the car's motion, so it will accelerate realistically and respond correctly to collisions.  
  
In a script, the [FixedUpdate](MonoBehaviour.FixedUpdate.md) function is recommended as the place to apply forces and change Rigidbody settings (as opposed to [Update](MonoBehaviour.Update.md), which is used for most other frame update tasks). The reason for this is that physics updates are carried out in measured time steps that don't coincide with the frame update. FixedUpdate is called immediately before each physics update and so any changes made there will be processed directly.  
  
A common problem when starting out with Rigidbodies is that the game physics appears to run in "slow motion". This is actually due to the scale used for your models. The default gravity settings assume that one world unit corresponds to one metre of distance. With non-physical games, it doesn't make much difference if your models are all 100 units long but when using physics, they will be treated as very large objects. If a large scale is used for objects that are supposed to be small, they will appear to fall very slowly - the physics engine thinks they are very large objects falling over very large distances. With this in mind, be sure to keep your objects more or less at their scale in real life (so a car should be about 4 units = 4 metres, for example).

### Properties

| Property | Description |
| --- | --- |
| [angularDamping](Rigidbody-angularDamping.md) | The angular damping of the object. |
| [angularVelocity](Rigidbody-angularVelocity.md) | The angular velocity vector of the rigidbody measured in radians per second. |
| [automaticCenterOfMass](Rigidbody-automaticCenterOfMass.md) | Whether or not to calculate the center of mass automatically. |
| [automaticInertiaTensor](Rigidbody-automaticInertiaTensor.md) | Whether or not to calculate the inertia tensor automatically. |
| [centerOfMass](Rigidbody-centerOfMass.md) | The center of mass relative to the transform's origin. |
| [collisionDetectionMode](Rigidbody-collisionDetectionMode.md) | The Rigidbody's collision detection mode. |
| [constraints](Rigidbody-constraints.md) | Controls which degrees of freedom are allowed for the simulation of this Rigidbody. |
| [detectCollisions](Rigidbody-detectCollisions.md) | Should collision detection be enabled? (By default always enabled). |
| [excludeLayers](Rigidbody-excludeLayers.md) | The additional layers that all Colliders attached to this Rigidbody should exclude when deciding if the Collider can come into contact with another Collider. |
| [freezeRotation](Rigidbody-freezeRotation.md) | Controls whether physics will change the rotation of the object. |
| [includeLayers](Rigidbody-includeLayers.md) | The additional layers that all Colliders attached to this Rigidbody should include when deciding if the Collider can come into contact with another Collider. |
| [inertiaTensor](Rigidbody-inertiaTensor.md) | The inertia tensor of this body, defined as a diagonal matrix in a reference frame positioned at this body's center of mass and rotated by Rigidbody.inertiaTensorRotation. |
| [inertiaTensorRotation](Rigidbody-inertiaTensorRotation.md) | The rotation of the inertia tensor. |
| [interpolation](Rigidbody-interpolation.md) | Interpolation provides a way to manage the appearance of jitter in the movement of your Rigidbody GameObjects at run time. |
| [isKinematic](Rigidbody-isKinematic.md) | Controls whether physics affects the rigidbody. |
| [linearDamping](Rigidbody-linearDamping.md) | The linear damping of the Rigidbody linear velocity. |
| [linearVelocity](Rigidbody-linearVelocity.md) | The linear velocity vector of the rigidbody. It represents the rate of change of Rigidbody position. |
| [mass](Rigidbody-mass.md) | The mass of the rigidbody. |
| [maxAngularVelocity](Rigidbody-maxAngularVelocity.md) | The maximum angular velocity of the rigidbody measured in radians per second. |
| [maxDepenetrationVelocity](Rigidbody-maxDepenetrationVelocity.md) | Maximum velocity of a rigidbody when moving out of penetrating state. |
| [maxLinearVelocity](Rigidbody-maxLinearVelocity.md) | The maximum linear velocity of the rigidbody measured in meters per second. |
| [position](Rigidbody-position.md) | The position of the rigidbody. |
| [rotation](Rigidbody-rotation.md) | The rotation of the Rigidbody. |
| [sleepThreshold](Rigidbody-sleepThreshold.md) | The mass-normalized energy threshold, below which objects start going to sleep. |
| [solverIterations](Rigidbody-solverIterations.md) | The solverIterations determines how accurately Rigidbody joints and collision contacts are resolved. Overrides Physics.defaultSolverIterations. Must be positive. |
| [solverVelocityIterations](Rigidbody-solverVelocityIterations.md) | The solverVelocityIterations affects how how accurately Rigidbody joints and collision contacts are resolved. Overrides Physics.defaultSolverVelocityIterations. Must be positive. |
| [useGravity](Rigidbody-useGravity.md) | Controls whether gravity affects this rigidbody. |
| [worldCenterOfMass](Rigidbody-worldCenterOfMass.md) | The center of mass of the rigidbody in world space (Read Only). |

### Public Methods

| Method | Description |
| --- | --- |
| [AddExplosionForce](Rigidbody.AddExplosionForce.md) | Applies a force to a rigidbody that simulates explosion effects. |
| [AddForce](Rigidbody.AddForce.md) | Adds a force to the Rigidbody. |
| [AddForceAtPosition](Rigidbody.AddForceAtPosition.md) | Applies force at position. As a result this will apply a torque and force on the object. |
| [AddRelativeForce](Rigidbody.AddRelativeForce.md) | Adds a force to the rigidbody relative to its coordinate system. |
| [AddRelativeTorque](Rigidbody.AddRelativeTorque.md) | Adds a torque to the rigidbody relative to its coordinate system. |
| [AddTorque](Rigidbody.AddTorque.md) | Adds a torque to the rigidbody. |
| [ClosestPointOnBounds](Rigidbody.ClosestPointOnBounds.md) | The closest point to the bounding box of the attached colliders. |
| [GetAccumulatedForce](Rigidbody.GetAccumulatedForce.md) | Returns the force that the Rigidbody has accumulated before the simulation step. |
| [GetAccumulatedTorque](Rigidbody.GetAccumulatedTorque.md) | Returns the torque that the Rigidbody has accumulated before the simulation step. |
| [GetPointVelocity](Rigidbody.GetPointVelocity.md) | The velocity of the rigidbody at the point worldPoint in global space. |
| [GetRelativePointVelocity](Rigidbody.GetRelativePointVelocity.md) | The velocity relative to the rigidbody at the point relativePoint. |
| [IsSleeping](Rigidbody.IsSleeping.md) | Is the rigidbody sleeping? |
| [Move](Rigidbody.Move.md) | Moves the Rigidbody to position and rotates the Rigidbody to rotation. |
| [MovePosition](Rigidbody.MovePosition.md) | Moves the kinematic Rigidbody towards position. |
| [MoveRotation](Rigidbody.MoveRotation.md) | Rotates the rigidbody to rotation. |
| [PublishTransform](Rigidbody.PublishTransform.md) | Applies the position and rotation of the Rigidbody to the corresponding Transform component. |
| [ResetCenterOfMass](Rigidbody.ResetCenterOfMass.md) | Reset the center of mass of the rigidbody. |
| [ResetInertiaTensor](Rigidbody.ResetInertiaTensor.md) | Reset the inertia tensor value and rotation. |
| [Sleep](Rigidbody.Sleep.md) | Forces a rigidbody to sleep until woken up. |
| [SweepTest](Rigidbody.SweepTest.md) | Tests if a rigidbody would collide with anything, if it was moved through the Scene. |
| [SweepTestAll](Rigidbody.SweepTestAll.md) | Like Rigidbody.SweepTest, but returns all hits. |
| [WakeUp](Rigidbody.WakeUp.md) | Forces a rigidbody to wake up. |

### Messages

| Message | Description |
| --- | --- |
| [OnCollisionEnter](Rigidbody.OnCollisionEnter.md) | OnCollisionEnter is called when this collider/rigidbody has begun touching another rigidbody/collider. |
| [OnCollisionExit](Rigidbody.OnCollisionExit.md) | OnCollisionExit is called when this collider/rigidbody has stopped touching another rigidbody/collider. |
| [OnCollisionStay](Rigidbody.OnCollisionStay.md) | OnCollisionStay is called once per frame for every Collider or Rigidbody that touches another Collider or Rigidbody. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [BroadcastMessage](Component.BroadcastMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object or any of its children. |
| [CompareTag](Component.CompareTag.md) | Checks the GameObject's tag against the defined tag. |
| [GetComponent](Component.GetComponent.md) | Gets a reference to a component of type T on the same GameObject as the component specified. |
| [GetComponentInChildren](Component.GetComponentInChildren.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any child of the GameObject. |
| [GetComponentIndex](Component.GetComponentIndex.md) | Gets the index of the component on its parent GameObject. |
| [GetComponentInParent](Component.GetComponentInParent.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any parent of the GameObject. |
| [GetComponents](Component.GetComponents.md) | Gets references to all components of type T on the same GameObject as the component specified. |
| [GetComponentsInChildren](Component.GetComponentsInChildren.md) | Gets references to all components of type T on the same GameObject as the component specified, and any child of the GameObject. |
| [GetComponentsInParent](Component.GetComponentsInParent.md) | Gets references to all components of type T on the same GameObject as the component specified, and any parent of the GameObject. |
| [SendMessage](Component.SendMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object. |
| [SendMessageUpwards](Component.SendMessageUpwards.md) | Calls the method named methodName on every MonoBehaviour in this game object and on every ancestor of the behaviour. |
| [TryGetComponent](Component.TryGetComponent.md) | Gets the component of the specified type, if it exists. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
