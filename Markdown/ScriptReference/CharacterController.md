---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterController.html"
source_sha256: 851e893c6d4ed828a3071d4e6e8a8779c35c897ef008f16c0debd665bde91ebd
---

# CharacterController

class in
UnityEngine

/

Inherits from:[Collider](Collider.md)

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

[Switch to Manual](../Manual/class-CharacterController.md "Go to CharacterController Component in the Manual")

## Declaration

```csharp

```

### Description

A CharacterController allows you to easily do movement constrained by collisions without having to deal with a rigidbody.

A CharacterController is not affected by forces and will only move when you call the Move function.
It will then carry out the movement but be constrained by collisions.  
  
Additional resources: [Character Controller component](../Manual/class-CharacterController.md) and [Character animation examples](http://unity3d.com/learn/tutorials/modules/beginner/animation)

### Properties

| Property | Description |
| --- | --- |
| [center](CharacterController-center.md) | The center of the character's capsule relative to the transform's position. |
| [collisionFlags](CharacterController-collisionFlags.md) | What part of the capsule collided with the environment during the last CharacterController.Move call. |
| [detectCollisions](CharacterController-detectCollisions.md) | Determines whether other rigidbodies or character controllers collide with this character controller (by default this is always enabled). |
| [enableOverlapRecovery](CharacterController-enableOverlapRecovery.md) | Enables or disables overlap recovery. Used to depenetrate character controllers from static objects when an overlap is detected. |
| [height](CharacterController-height.md) | The height of the character's capsule. |
| [isGrounded](CharacterController-isGrounded.md) | Was the CharacterController touching the ground during the last move? |
| [minMoveDistance](CharacterController-minMoveDistance.md) | Gets or sets the minimum move distance of the character controller. |
| [radius](CharacterController-radius.md) | The radius of the character's capsule. |
| [skinWidth](CharacterController-skinWidth.md) | The character's collision skin width. |
| [slopeLimit](CharacterController-slopeLimit.md) | The character controllers slope limit in degrees. |
| [stepOffset](CharacterController-stepOffset.md) | The character controllers step offset in meters. |
| [velocity](CharacterController-velocity.md) | The current relative velocity of the Character (see notes). |

### Public Methods

| Method | Description |
| --- | --- |
| [Move](CharacterController.Move.md) | Supplies the movement of a GameObject with an attached CharacterController component. |
| [SimpleMove](CharacterController.SimpleMove.md) | Moves the character with speed. |

### Messages

| Message | Description |
| --- | --- |
| [OnControllerColliderHit](CharacterController.OnControllerColliderHit.md) | OnControllerColliderHit is called when the controller hits a collider while performing a Move. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [attachedArticulationBody](Collider-attachedArticulationBody.md) | The articulation body the collider is attached to. |
| [attachedRigidbody](Collider-attachedRigidbody.md) | The rigidbody the collider is attached to. |
| [bounds](Collider-bounds.md) | The world space bounding volume of the collider (Read Only). |
| [contactOffset](Collider-contactOffset.md) | Contact offset value of this collider. |
| [enabled](Collider-enabled.md) | Enabled Colliders will collide with other Colliders, disabled Colliders won't. |
| [excludeLayers](Collider-excludeLayers.md) | The additional layers that this Collider should exclude when deciding if the Collider can contact another Collider. |
| [GeometryHolder](Collider.GeometryHolder.md) | The structure holding the geometric shape of the collider and its type. (Read Only) |
| [hasModifiableContacts](Collider-hasModifiableContacts.md) | Specify whether this Collider's contacts are modifiable or not. |
| [includeLayers](Collider-includeLayers.md) | The additional layers that this Collider should include when deciding if the Collider can contact another Collider. |
| [isTrigger](Collider-isTrigger.md) | Specify if this collider is configured as a trigger. |
| [layerOverridePriority](Collider-layerOverridePriority.md) | A decision priority assigned to this Collider used when there is a conflicting decision on whether a Collider can contact another Collider. |
| [material](Collider-material.md) | The material used by the collider. |
| [providesContacts](Collider-providesContacts.md) | Whether or not this Collider generates contacts for Physics.ContactEvent. |
| [sharedMaterial](Collider-sharedMaterial.md) | The shared physics material of this collider. |
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClosestPoint](Collider.ClosestPoint.md) | The closest point on the collider given a specified location. |
| [ClosestPointOnBounds](Collider.ClosestPointOnBounds.md) | The closest point to the bounding box of the attached collider. |
| [GetGeometry](Collider.GetGeometry.md) | Returns the geometric shape of the collider of the requested type. |
| [Raycast](Collider.Raycast.md) | Casts a Ray that ignores all Colliders except this one. |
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

### Messages

| Message | Description |
| --- | --- |
| [OnCollisionEnter](Collider.OnCollisionEnter.md) | OnCollisionEnter is called when this collider/rigidbody has begun touching another rigidbody/collider. |
| [OnCollisionExit](Collider.OnCollisionExit.md) | OnCollisionExit is called when this collider/rigidbody has stopped touching another rigidbody/collider. |
| [OnCollisionStay](Collider.OnCollisionStay.md) | OnCollisionStay is called once per frame for every Collider or Rigidbody that touches another Collider or Rigidbody. |
| [OnTriggerEnter](Collider.OnTriggerEnter.md) | Called when a Collider with the Collider.isTrigger property overlaps another Collider. |
| [OnTriggerExit](Collider.OnTriggerExit.md) | OnTriggerExit is called when the Collider other has stopped touching the trigger. |
| [OnTriggerStay](Collider.OnTriggerStay.md) | OnTriggerStay is called almost all the frames for every Collider other that is touching the trigger. The function is on the physics timer so it won't necessarily run every frame. |
