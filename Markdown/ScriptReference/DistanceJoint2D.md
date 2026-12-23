---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DistanceJoint2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DistanceJoint2D.html"
source_sha256: a0ff110a60bfde690514e2479da432749d6c6f5aae740bb49c1da6db8065ff57
---

# DistanceJoint2D

class in
UnityEngine

/

Inherits from:[AnchoredJoint2D](AnchoredJoint2D.md)

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Joint that keeps two Rigidbody2D objects a fixed distance apart.

Note that unlike the SpringJoint2D component, the distance separating the objects is truly fixed and does not allow for any stretching.  
  
Additional resources: [HingeJoint2D](HingeJoint2D.md) class, [SliderJoint2D](SliderJoint2D.md) class, [SpringJoint2D](SpringJoint2D.md) class.

### Properties

| Property | Description |
| --- | --- |
| [autoConfigureDistance](DistanceJoint2D-autoConfigureDistance.md) | Should the distance be calculated automatically? |
| [distance](DistanceJoint2D-distance.md) | The distance separating the two ends of the joint. |
| [maxDistanceOnly](DistanceJoint2D-maxDistanceOnly.md) | Whether to maintain a maximum distance only or not. If not then the absolute distance will be maintained instead. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [anchor](AnchoredJoint2D-anchor.md) | The joint's anchor point on the object that has the joint component. |
| [autoConfigureConnectedAnchor](AnchoredJoint2D-autoConfigureConnectedAnchor.md) | Should the connectedAnchor be calculated automatically? |
| [connectedAnchor](AnchoredJoint2D-connectedAnchor.md) | The joint's anchor point on the second object (ie, the one which doesn't have the joint component). |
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
