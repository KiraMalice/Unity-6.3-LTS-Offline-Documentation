---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainLayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainLayer.html"
source_sha256: 46ba647ea8c62d162aa3cdabf83203244a3090d406e5a14cc7aaf637da054130
---

# TerrainLayer

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.TerrainModule](UnityEngine.TerrainModule.md)

[Switch to Manual](../Manual/class-TerrainLayer.md "Go to TerrainLayer Component in the Manual")

## Declaration

```csharp

```

### Description

Description of a terrain layer.

### Properties

| Property | Description |
| --- | --- |
| [diffuseRemapMax](TerrainLayer-diffuseRemapMax.md) | A Vector4 value specifying the maximum RGBA value that the diffuse texture maps to when the value of the channel is 1. |
| [diffuseRemapMin](TerrainLayer-diffuseRemapMin.md) | A Vector4 value specifying the minimum RGBA value that the diffuse texture maps to when the value of the channel is 0. |
| [diffuseTexture](TerrainLayer-diffuseTexture.md) | The diffuse texture used by the terrain layer. |
| [maskMapRemapMax](TerrainLayer-maskMapRemapMax.md) | A Vector4 value specifying the maximum RGBA value that the mask map texture maps to when the value of the channel is 1. |
| [maskMapRemapMin](TerrainLayer-maskMapRemapMin.md) | A Vector4 value specifying the minimum RGBA value that the mask map texture maps to when the value of the channel is 0. |
| [maskMapTexture](TerrainLayer-maskMapTexture.md) | The mask map texture used by the terrain layer. |
| [metallic](TerrainLayer-metallic.md) | Metallic factor used by the terrain layer. |
| [normalMapTexture](TerrainLayer-normalMapTexture.md) | Normal map texture used by the terrain layer. |
| [normalScale](TerrainLayer-normalScale.md) | A float value that scales the normal vector. The minimum value is 0, the maximum value is 1. |
| [smoothness](TerrainLayer-smoothness.md) | Smoothness of the specular reflection. |
| [smoothnessSource](TerrainLayer-smoothnessSource.md) | Choose the source for smoothness value. |
| [specular](TerrainLayer-specular.md) | Specular color. |
| [tileOffset](TerrainLayer-tileOffset.md) | UV tiling offset. |
| [tileSize](TerrainLayer-tileSize.md) | UV Tiling size. |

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
