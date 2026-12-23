---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LODGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LODGroup.html"
source_sha256: bab8b0850c60263e85cfe686083ced8b10e418af90168af8faec71e657e18845
---

# LODGroup

class in
UnityEngine

/

Inherits from:[Component](Component.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-LODGroup.md "Go to LODGroup Component in the Manual")

## Declaration

```csharp

```

### Description

LODGroup lets you group multiple Renderers into LOD levels.

This can be used to switch between different LOD levels at runtime based on size on screen.

### Static Properties

| Property | Description |
| --- | --- |
| [crossFadeAnimationDuration](LODGroup-crossFadeAnimationDuration.md) | The cross-fading animation duration in seconds. ArgumentException will be thrown if it is set to zero or a negative value. |

### Properties

| Property | Description |
| --- | --- |
| [animateCrossFading](LODGroup-animateCrossFading.md) | Specify if the cross-fading should be animated by time. The animation duration is specified globally as crossFadeAnimationDuration. |
| [enabled](LODGroup-enabled.md) | Allows you to enable or disable the LODGroup. |
| [fadeMode](LODGroup-fadeMode.md) | The LOD fade mode used. |
| [lastLODBillboard](LODGroup-lastLODBillboard.md) | Specify whether the last LOD level is a BillboardRenderer. |
| [localReferencePoint](LODGroup-localReferencePoint.md) | The local reference point against which the LOD distance is calculated. |
| [lodCount](LODGroup-lodCount.md) | The number of LOD levels. |
| [size](LODGroup-size.md) | The size of the LOD object in local space. |

### Public Methods

| Method | Description |
| --- | --- |
| [ForceLOD](LODGroup.ForceLOD.md) | Disable automatic LOD selection based on camera distance by forcing a specific LOD level, or revert to the default automatic behavior by passing a negative value as parameter. |
| [GetLODs](LODGroup.GetLODs.md) | Returns the array of LODs. |
| [RecalculateBounds](LODGroup.RecalculateBounds.md) | Recalculate the bounding region for the LODGroup. This process can be slow. To avoid lag, call this function infrequently. |
| [SetLODs](LODGroup.SetLODs.md) | Set the LODs for the LOD group. This removes any existing LODs configured on the LODGroup. |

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
