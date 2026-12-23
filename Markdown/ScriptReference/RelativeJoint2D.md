---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RelativeJoint2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RelativeJoint2D.html"
source_sha256: 8a2f0bcf156b1c7ae686a8b4c34501fae84d7d1b908b0a02078dbf25cccb9324
---

# RelativeJoint2D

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

Keeps two [Rigidbody2D](Rigidbody2D.md) at their relative orientations.

Two [Rigidbody2D](Rigidbody2D.md) connected together with this joint will have forces applied to them to keep them both at their relative linear and angular offsets. If the joint is not connected to another [Rigidbody2D](Rigidbody2D.md) then the body with the joint will stay at its current linear and angular offset in world-space i.e. it will be anchored to the implicit static ground-body.  
  
You control the maximum linear force applied to maintain the [linearOffset](RelativeJoint2D-linearOffset.md) by using [maxForce](RelativeJoint2D-maxForce.md).  
  
You control the maximum torque applied to maintain the [angularOffset](RelativeJoint2D-angularOffset.md) by using [maxTorque](RelativeJoint2D-maxTorque.md)  
  
Additional resources: [linearOffset](RelativeJoint2D-linearOffset.md), [angularOffset](RelativeJoint2D-angularOffset.md), [maxForce](RelativeJoint2D-maxForce.md), [maxTorque](RelativeJoint2D-maxTorque.md).

### Properties

| Property | Description |
| --- | --- |
| [angularOffset](RelativeJoint2D-angularOffset.md) | The current angular offset between the Rigidbody2D that the joint connects. |
| [autoConfigureOffset](RelativeJoint2D-autoConfigureOffset.md) | Should both the linearOffset and angularOffset be calculated automatically? |
| [correctionScale](RelativeJoint2D-correctionScale.md) | Scales both the linear and angular forces used to correct the required relative orientation. |
| [linearOffset](RelativeJoint2D-linearOffset.md) | The current linear offset between the Rigidbody2D that the joint connects. |
| [maxForce](RelativeJoint2D-maxForce.md) | The maximum force that can be generated when trying to maintain the relative joint constraint. |
| [maxTorque](RelativeJoint2D-maxTorque.md) | The maximum torque that can be generated when trying to maintain the relative joint constraint. |
| [target](RelativeJoint2D-target.md) | The world-space position that is currently trying to be maintained. |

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
