---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint.html"
source_sha256: 9f56647a76c54b2cfb4e6ee7a07418a30965bd84afaf5b91e56d6d49bf7efd42
---

# Joint

class in
UnityEngine

/

Inherits from:[Component](Component.md)

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

Joint is the base class for all joints.

Additional resources: [CharacterJoint](CharacterJoint.md), [HingeJoint](HingeJoint.md), [SpringJoint](SpringJoint.md), [FixedJoint](FixedJoint.md), [ConfigurableJoint](ConfigurableJoint.md).

### Properties

| Property | Description |
| --- | --- |
| [anchor](Joint-anchor.md) | The Position of the anchor around which the joints motion is constrained. |
| [autoConfigureConnectedAnchor](Joint-autoConfigureConnectedAnchor.md) | Should the connectedAnchor be calculated automatically? |
| [axis](Joint-axis.md) | The Direction of the axis around which the body is constrained. |
| [breakForce](Joint-breakForce.md) | The force that needs to be applied for this joint to break. |
| [breakTorque](Joint-breakTorque.md) | The torque that needs to be applied for this joint to break. To be able to break, a joint must be \_Locked\_ or \_Limited\_ on the axis of rotation where the torque is being applied. This means that some joints cannot break, such as an unconstrained Configurable Joint. |
| [connectedAnchor](Joint-connectedAnchor.md) | Position of the anchor relative to the connected Rigidbody. |
| [connectedArticulationBody](Joint-connectedArticulationBody.md) | A reference to an articulation body this joint connects to. |
| [connectedBody](Joint-connectedBody.md) | A reference to another rigidbody this joint connects to. |
| [connectedMassScale](Joint-connectedMassScale.md) | The scale to apply to the inverse mass and inertia tensor of the connected body prior to solving the constraints. |
| [currentForce](Joint-currentForce.md) | The force applied by the solver to satisfy all constraints. |
| [currentTorque](Joint-currentTorque.md) | The torque applied by the solver to satisfy all constraints. |
| [enableCollision](Joint-enableCollision.md) | Enable collision between bodies connected with the joint. |
| [enablePreprocessing](Joint-enablePreprocessing.md) | Toggle preprocessing for this joint. |
| [massScale](Joint-massScale.md) | The scale to apply to the inverse mass and inertia tensor of the body prior to solving the constraints. |

### Messages

| Message | Description |
| --- | --- |
| [OnJointBreak](Joint.OnJointBreak.md) | Called when a joint attached to the same game object broke. |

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
