---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.html"
source_sha256: 9df67973e07b87f82ed77d063b7f4d9675ae693144d8665a73c894b75f70891e
---

# Rigidbody2D

class in
UnityEngine

/

Inherits from:[Component](Component.md)

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Provides physics movement and other dynamics, and the ability to attach [Collider2D](Collider2D.md) to it.

The [Rigidbody2D](Rigidbody2D.md) is a fundamental physics component that provides multiple simulation dynamics, such as [Rigidbody2D.position](Rigidbody2D-position.md) and [Rigidbody2D.rotation](Rigidbody2D-rotation.md) for pose control, and [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) and [Rigidbody2D.angularVelocity](Rigidbody2D-angularVelocity.md) for velocity control.  
  
You can attach multiple [Collider2D](Collider2D.md) to a [Rigidbody2D](Rigidbody2D.md) to detect collisions and provide a collision response when you set [Rigidbody2D.bodyType](Rigidbody2D-bodyType.md) to [RigidbodyType2D.Dynamic](RigidbodyType2D.Dynamic.md).

### Properties

| Property | Description |
| --- | --- |
| [angularDamping](Rigidbody2D-angularDamping.md) | The angular damping of the Rigidbody2D angular velocity. |
| [angularVelocity](Rigidbody2D-angularVelocity.md) | Angular velocity in degrees per second. |
| [attachedColliderCount](Rigidbody2D-attachedColliderCount.md) | Returns the number of Collider2D attached to this Rigidbody2D. |
| [bodyType](Rigidbody2D-bodyType.md) | The physical behaviour type of the Rigidbody2D. |
| [centerOfMass](Rigidbody2D-centerOfMass.md) | The center of mass of the rigidBody in local space. |
| [collisionDetectionMode](Rigidbody2D-collisionDetectionMode.md) | The method used by the physics engine to check if two objects have collided. |
| [constraints](Rigidbody2D-constraints.md) | Controls which degrees of freedom are allowed for the simulation of this Rigidbody2D. |
| [excludeLayers](Rigidbody2D-excludeLayers.md) | The additional Layers that all Collider2D attached to this Rigidbody2D should exclude when deciding if a contact with another Collider2D should happen or not. |
| [freezeRotation](Rigidbody2D-freezeRotation.md) | Controls whether physics will change the rotation of the object. |
| [gravityScale](Rigidbody2D-gravityScale.md) | The degree to which this object is affected by gravity. |
| [includeLayers](Rigidbody2D-includeLayers.md) | The additional Layers that all Collider2D attached to this Rigidbody2D should include when deciding if a contact with another Collider2D should happen or not. |
| [inertia](Rigidbody2D-inertia.md) | The Rigidbody's resistance to changes in angular velocity (rotation). |
| [interpolation](Rigidbody2D-interpolation.md) | Physics interpolation used between updates. |
| [linearDamping](Rigidbody2D-linearDamping.md) | The linear damping of the Rigidbody2D linear velocity. |
| [linearVelocity](Rigidbody2D-linearVelocity.md) | The linear velocity of the Rigidbody2D represents the rate of change over time of the Rigidbody2D position in world-units. |
| [linearVelocityX](Rigidbody2D-linearVelocityX.md) | The X component of the linear velocity of the Rigidbody2D in world-units per second. |
| [linearVelocityY](Rigidbody2D-linearVelocityY.md) | The Y component of the linear velocity of the Rigidbody2D in world-units per second. |
| [localToWorldMatrix](Rigidbody2D-localToWorldMatrix.md) | The transformation matrix used to transform the Rigidbody2D to world space. |
| [mass](Rigidbody2D-mass.md) | Mass of the Rigidbody. |
| [position](Rigidbody2D-position.md) | The position of the rigidbody. |
| [rotation](Rigidbody2D-rotation.md) | The rotation of the rigidbody. |
| [sharedMaterial](Rigidbody2D-sharedMaterial.md) | The PhysicsMaterial2D that is applied to all Collider2D attached to this Rigidbody2D. |
| [simulated](Rigidbody2D-simulated.md) | Indicates whether the rigid body should be simulated or not by the physics system. |
| [sleepMode](Rigidbody2D-sleepMode.md) | The sleep state that the rigidbody will initially be in. |
| [totalForce](Rigidbody2D-totalForce.md) | The total amount of force that has been explicitly applied to this Rigidbody2D since the last physics simulation step. |
| [totalTorque](Rigidbody2D-totalTorque.md) | The total amount of torque that has been explicitly applied to this Rigidbody2D since the last physics simulation step. |
| [useAutoMass](Rigidbody2D-useAutoMass.md) | Should the total rigid-body mass be automatically calculated from the Collider2D.density of attached colliders? |
| [useFullKinematicContacts](Rigidbody2D-useFullKinematicContacts.md) | Should kinematic/kinematic and kinematic/static collisions be allowed? |
| [worldCenterOfMass](Rigidbody2D-worldCenterOfMass.md) | Gets the center of mass of the rigidBody in global space. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddForce](Rigidbody2D.AddForce.md) | Apply a force to the rigidbody. |
| [AddForceAtPosition](Rigidbody2D.AddForceAtPosition.md) | Apply a force at a given position in space. |
| [AddForceX](Rigidbody2D.AddForceX.md) | Adds a force to the X component of the Rigidbody2D.linearVelocity only leaving the Y component of the world space Rigidbody2D.linearVelocity untouched. |
| [AddForceY](Rigidbody2D.AddForceY.md) | Adds a force to the Y component of the Rigidbody2D.linearVelocity only leaving the X component of the world space Rigidbody2D.linearVelocity untouched. |
| [AddRelativeForce](Rigidbody2D.AddRelativeForce.md) | Adds a force to the local space Rigidbody2D.linearVelocity. In other words, the force is applied in the rotated coordinate space of the Rigidbody2D. |
| [AddRelativeForceX](Rigidbody2D.AddRelativeForceX.md) | Adds a force to the X component of the Rigidbody2D.linearVelocity in the local space of the Rigidbody2D only leaving the Y component of the local space Rigidbody2D.linearVelocity untouched. |
| [AddRelativeForceY](Rigidbody2D.AddRelativeForceY.md) | Adds a force to the Y component of the Rigidbody2D.linearVelocity in the local space of the Rigidbody2D only leaving the X component of the local space Rigidbody2D.linearVelocity untouched. |
| [AddTorque](Rigidbody2D.AddTorque.md) | Apply a torque at the rigidbody's centre of mass. |
| [Cast](Rigidbody2D.Cast.md) | All the Collider2D shapes attached to the Rigidbody2D are cast into the Scene starting at each Collider position ignoring the Colliders attached to the same Rigidbody2D. |
| [ClosestPoint](Rigidbody2D.ClosestPoint.md) | Returns a point on the perimeter of all enabled Colliders attached to this Rigidbody that is closest to the specified position. |
| [Distance](Rigidbody2D.Distance.md) | Calculates the minimum distance of this collider against all Collider2D attached to this Rigidbody2D. |
| [GetAttachedColliders](Rigidbody2D.GetAttachedColliders.md) | Returns all Collider2D that are attached to this Rigidbody2D. |
| [GetContacts](Rigidbody2D.GetContacts.md) | Retrieves all contact points for all of the Collider(s) attached to this Rigidbody. |
| [GetPoint](Rigidbody2D.GetPoint.md) | Get a local space point given the point point in rigidBody global space. |
| [GetPointVelocity](Rigidbody2D.GetPointVelocity.md) | The velocity of the rigidbody at the point Point in global space. |
| [GetRelativePoint](Rigidbody2D.GetRelativePoint.md) | Get a global space point given the point relativePoint in rigidBody local space. |
| [GetRelativePointVelocity](Rigidbody2D.GetRelativePointVelocity.md) | The velocity of the rigidbody at the point Point in local space. |
| [GetRelativeVector](Rigidbody2D.GetRelativeVector.md) | Get a global space vector given the vector relativeVector in rigidBody local space. |
| [GetShapes](Rigidbody2D.GetShapes.md) | Gets all the PhysicsShape2D used by all Collider2D attached to the Rigidbody2D. |
| [GetVector](Rigidbody2D.GetVector.md) | Get a local space vector given the vector vector in rigidBody global space. |
| [IsAwake](Rigidbody2D.IsAwake.md) | Is the rigidbody "awake"? |
| [IsSleeping](Rigidbody2D.IsSleeping.md) | Is the rigidbody "sleeping"? |
| [IsTouching](Rigidbody2D.IsTouching.md) | Checks whether the collider is touching any of the collider(s) attached to this rigidbody or not. |
| [IsTouchingLayers](Rigidbody2D.IsTouchingLayers.md) | Checks whether any of the collider(s) attached to this rigidbody are touching any colliders on the specified layerMask or not. |
| [MovePosition](Rigidbody2D.MovePosition.md) | Moves the rigidbody to position. |
| [MovePositionAndRotation](Rigidbody2D.MovePositionAndRotation.md) | Moves the rigidbody position to position and the rigidbody angle to angle. |
| [MoveRotation](Rigidbody2D.MoveRotation.md) | Rotates the Rigidbody to angle (given in degrees). |
| [Overlap](Rigidbody2D.Overlap.md) | Get a list of all Colliders that overlap all Colliders attached to this Rigidbody2D. |
| [OverlapPoint](Rigidbody2D.OverlapPoint.md) | Check if any of the Rigidbody2D colliders overlap a point in space. |
| [SetRotation](Rigidbody2D.SetRotation.md) | Sets the rotation of the Rigidbody2D to angle (given in degrees). |
| [Sleep](Rigidbody2D.Sleep.md) | Make the rigidbody "sleep". |
| [Slide](Rigidbody2D.Slide.md) | Slide the Rigidbody2D using the specified velocity integrated over deltaTime using the configuration specified by slideMovement. |
| [WakeUp](Rigidbody2D.WakeUp.md) | Disables the "sleeping" state of a rigidbody. |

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
