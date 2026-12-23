---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffectAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffectAsset.html"
source_sha256: b927e7d4fb308d35db530e1ed980c73986fba237e57fae3b256d8b7d481187b6
---

# VisualEffectAsset

class in
UnityEngine.VFX

/

Inherits from:[VFX.VisualEffectObject](VFX.VisualEffectObject.md)

## Declaration

```csharp

```

### Description

This class contains a graph of the elements needed to describe a visual effect. These include: the visual effects system, generated shaders, and compiled data.

Additional resources: [VisualEffect](VFX.VisualEffect.md).

### Static Properties

| Property | Description |
| --- | --- |
| [PlayEventID](VFX.VisualEffectAsset.PlayEventID.md) | The default name ID of the play event. |
| [PlayEventName](VFX.VisualEffectAsset.PlayEventName.md) | The default name of the play event. |
| [StopEventID](VFX.VisualEffectAsset.StopEventID.md) | The default name ID of the stop event. |
| [StopEventName](VFX.VisualEffectAsset.StopEventName.md) | The default name of the stop event. |

### Constructors

| Constructor | Description |
| --- | --- |
| [VisualEffectAsset](VFX.VisualEffectAsset-ctor.md) | The visual effect Asset constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetEvents](VFX.VisualEffectAsset.GetEvents.md) | Gets the name of every Event connected to a system. |
| [GetExposedProperties](VFX.VisualEffectAsset.GetExposedProperties.md) | Gets the name and type of every exposed property. |
| [GetExposedSpace](VFX.VisualEffectAsset.GetExposedSpace.md) | Provides the configured space of an exposed property in VisualEffectAsset. |
| [GetTextureDimension](VFX.VisualEffectAsset.GetTextureDimension.md) | Gets the TextureDimension of a named exposed Texture. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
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
