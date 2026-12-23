---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TargetJoint2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TargetJoint2D.html"
source_sha256: a9e6c4be3c505e8df9d48efb001d2783f5939ad1a1402646c143df4ac0fff932
---

# TargetJoint2D

class in
UnityEngine

/

Inherits from:[Joint2D](Joint2D.md)

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The joint attempts to move a [Rigidbody2D](Rigidbody2D.md) to a specific target position.

This joint is the only joint that doesn't connect two [Rigidbody2D](Rigidbody2D.md) together. Instead, it only operates on the single body it is connected to.  
  
When connected, it will attempt to move the body to a specified [target](TargetJoint2D-target.md) position. When setting a target you can also set the [anchor](TargetJoint2D-anchor.md) position which is a point relative to the [Rigidbody2D](Rigidbody2D.md) where forces will be applied.  
  
The joint moves the body using a configurable spring that has a force limit.  
  
An example usage for this joint might be to enable [Collider2D](Collider2D.md) to be dragged, selecting an anchor point and moving the body to the position under the mouse.

### Properties

| Property | Description |
| --- | --- |
| [anchor](TargetJoint2D-anchor.md) | The local-space anchor on the rigid-body the joint is attached to. |
| [autoConfigureTarget](TargetJoint2D-autoConfigureTarget.md) | Should the target be calculated automatically? |
| [dampingRatio](TargetJoint2D-dampingRatio.md) | The amount by which the target spring force is reduced in proportion to the movement speed. |
| [frequency](TargetJoint2D-frequency.md) | The frequency at which the target spring oscillates around the target position. |
| [maxForce](TargetJoint2D-maxForce.md) | The maximum force that can be generated when trying to maintain the target joint constraint. |
| [target](TargetJoint2D-target.md) | The world-space position that the joint will attempt to move the body to. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [enabled](Behaviour-enabled.md) | True if this Behaviour is enabled, otherwise false. |
| [isActiveAndEnabled](Behaviour-isActiveAndEnabled.md) | Checks whether a component is enabled, attached to a GameObject that is active in the hierarchy, and the component's OnEnable has been called. |
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [attachedRigidbody](Joint2D-attachedRigidbody.md) | The Rigidbody2D attached to the Joint2D. |
| [breakAction](Joint2D-breakAction.md) | The action to take when the joint breaks the breakForce or breakTorque. |
| [breakForce](Joint2D-breakForce.md) | The force that needs to be applied for this joint to break. |
| [breakTorque](Joint2D-breakTorque.md) | The torque that needs to be applied for this joint to break. |
| [connectedBody](Joint2D-connectedBody.md) | The Rigidbody2D object to which the other end of the joint is attached (ie, the object without the joint component). |
| [enableCollision](Joint2D-enableCollision.md) | Should the two Rigidbody2D connected with this joint collide with each other? |
| [reactionForce](Joint2D-reactionForce.md) | Gets the reaction force of the joint. |
| [reactionTorque](Joint2D-reactionTorque.md) | Gets the reaction torque of the joint. |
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
| [GetReactionForce](Joint2D.GetReactionForce.md) | Gets the reaction force of the joint given the specified timeStep. |
| [GetReactionTorque](Joint2D.GetReactionTorque.md) | Gets the reaction torque of the joint given the specified timeStep. |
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
| [OnJointBreak2D](Joint2D.OnJointBreak2D.md) | Called when a Joint2D attached to the same game object breaks. |
