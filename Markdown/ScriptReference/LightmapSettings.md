---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapSettings.html"
source_sha256: f0346a1bf57e8c57237d994fb2b847ed8460f6d64f84588721e39cdb893af413
---

# LightmapSettings

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Stores lightmaps of the Scene.

A Scene can have several lightmaps stored in it, and [Renderer](Renderer.md) components can use those
lightmaps. This makes it possible to use the same material on multiple objects, while
each object can refer to a different lightmap or different portion of the same lightmap.  
  
Additional resources: [LightmapData](LightmapData.md) class, [Renderer.lightmapIndex](Renderer-lightmapIndex.md)

### Static Properties

| Property | Description |
| --- | --- |
| [lightmaps](LightmapSettings-lightmaps.md) | The array containing lightmap textures for all currently loaded scenes. |
| [lightmapsMode](LightmapSettings-lightmapsMode.md) | NonDirectional or CombinedDirectional Specular lightmaps rendering mode. |
| [lightProbes](LightmapSettings-lightProbes.md) | Baked Light Probe data. |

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
