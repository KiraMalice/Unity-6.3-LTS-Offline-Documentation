---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PointEffector2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PointEffector2D.html"
source_sha256: 8d7596861ee321731b08a918ac88a662afa8588cc7b6895c87eac26da2ce9a97
---

# PointEffector2D

class in
UnityEngine

/

Inherits from:[Effector2D](Effector2D.md)

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Applies forces to attract/repulse against a point.

When the source [Collider2D](Collider2D.md) is a trigger, the effector will apply forces whenever the target [Collider2D](Collider2D.md) overlaps the source. When the source [Collider](Collider.md) isn't a trigger, the effector will apply forces whenever the target [Collider2D](Collider2D.md) is in contact with the source only.  
  
This effector is designed primarily to work with source [Collider2D](Collider2D.md) that are set as triggers so that target [Collider2D](Collider2D.md) can overlap the defined area.

### Properties

| Property | Description |
| --- | --- |
| [angularDamping](PointEffector2D-angularDamping.md) | The angular damping to apply to rigid-bodies. |
| [distanceScale](PointEffector2D-distanceScale.md) | The scale applied to the calculated distance between source and target. |
| [forceMagnitude](PointEffector2D-forceMagnitude.md) | The magnitude of the force to be applied. |
| [forceMode](PointEffector2D-forceMode.md) | The mode used to apply the effector force. |
| [forceSource](PointEffector2D-forceSource.md) | The source which is used to calculate the centroid point of the effector. The distance from the target is defined from this point. |
| [forceTarget](PointEffector2D-forceTarget.md) | The target for where the effector applies any force. |
| [forceVariation](PointEffector2D-forceVariation.md) | The variation of the magnitude of the force to be applied. |
| [linearDamping](PointEffector2D-linearDamping.md) | The linear damping to apply to rigid-bodies. |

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
| [colliderMask](Effector2D-colliderMask.md) | The mask used to select specific layers allowed to interact with the effector. |
| [useColliderMask](Effector2D-useColliderMask.md) | Should the collider-mask be used or the global collision matrix? |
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
