---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingDataAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingDataAsset.html"
source_sha256: ad728c400ad5f22ad9466e7456253e753f52eb8ee00069e3f455b04deb674efc
---

# LightingDataAsset

class in
UnityEditor

/

Inherits from:[Object](Object.md)

## Declaration

```csharp

```

### Description

The lighting data asset used by the active Scene.

Please note that modifying this value currently does not affect the Scene immediately, the lighting data is only patched into the active Scene when loading the Scene.

### Constructors

| Constructor | Description |
| --- | --- |
| [LightingDataAsset](LightingDataAsset-ctor.md) | Constructs an empty LightingDataAsset associated with specific scene. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetAmbientProbe](LightingDataAsset.GetAmbientProbe.md) | Gets the ambient probe stored in a LightingDataAsset in L2 spherical harmonic encoding. |
| [GetDefaultReflectionCubemap](LightingDataAsset.GetDefaultReflectionCubemap.md) | Gets the default reflection cubemap stored in a LightingDataAsset. |
| [SetAmbientProbe](LightingDataAsset.SetAmbientProbe.md) | Sets the ambient probe stored in a LightingDataAsset. |
| [SetDefaultReflectionCubemap](LightingDataAsset.SetDefaultReflectionCubemap.md) | Sets the default reflection cubemap stored in a LightingDataAsset. |
| [SetLights](LightingDataAsset.SetLights.md) | Overwrites the Lights referenced by a LightingDataAsset. |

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
