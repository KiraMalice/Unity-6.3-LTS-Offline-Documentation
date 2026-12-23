---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuoyancyEffector2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuoyancyEffector2D.html"
source_sha256: 75fbf74003e8ce837e3063bfbeb03a2375de5c23856cfb371d0447aded78d63d
---

# BuoyancyEffector2D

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

Applies forces to simulate buoyancy, fluid-flow and fluid damping.

When any [Collider2D](Collider2D.md) overlap the area defined by the effector, calculations are made to determine if they are below the [surfaceLevel](BuoyancyEffector2D-surfaceLevel.md). If they are not, no forces are applied. If they are then the effector will apply buoyancy forces in an attempt to move the [Collider2D](Collider2D.md) to the [surfaceLevel](BuoyancyEffector2D-surfaceLevel.md) i.e. they will float.  
  
This effector is designed primarily to work with [Collider2D](Collider2D.md) that are set as triggers so that [Collider2D](Collider2D.md) can overlap the defined area and have buoyancy forces applied to them.

### Properties

| Property | Description |
| --- | --- |
| [angularDamping](BuoyancyEffector2D-angularDamping.md) | A force applied to slow angular movement of any Collider2D in contact with the effector. |
| [density](BuoyancyEffector2D-density.md) | The density of the fluid used to calculate the buoyancy forces. |
| [flowAngle](BuoyancyEffector2D-flowAngle.md) | The angle of the force used to similate fluid flow. |
| [flowMagnitude](BuoyancyEffector2D-flowMagnitude.md) | The magnitude of the force used to similate fluid flow. |
| [flowVariation](BuoyancyEffector2D-flowVariation.md) | The random variation of the force used to similate fluid flow. |
| [linearDamping](BuoyancyEffector2D-linearDamping.md) | A force applied to slow linear movement of any Collider2D in contact with the effector. |
| [surfaceLevel](BuoyancyEffector2D-surfaceLevel.md) | Defines an arbitrary horizontal line that represents the fluid surface level. |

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
