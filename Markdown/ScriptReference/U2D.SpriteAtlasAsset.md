---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasAsset.html"
source_sha256: 7d2b0fcd4db34a8fe531150c4fbce2a3854ea6d4b4efe0627ac3c29f91cb4698
---

# SpriteAtlasAsset

class in
UnityEditor.U2D

/

Inherits from:[Object](Object.md)

## Declaration

```csharp

```

### Description

SpriteAtlasAsset stores inputs for generating SpriteAtlas and generates atlas textures on Import.

### Properties

| Property | Description |
| --- | --- |
| [isVariant](U2D.SpriteAtlasAsset-isVariant.md) | Checks whether the Sprite Atlas Importer set the Sprite Atlas as a Variant. |

### Public Methods

| Method | Description |
| --- | --- |
| [Add](U2D.SpriteAtlasAsset.Add.md) | Add an array of Assets to the packable objects list. |
| [GetMasterAtlas](U2D.SpriteAtlasAsset.GetMasterAtlas.md) | Gets the Master Sprite Atlas for the given Variant Sprite Atlas. |
| [Remove](U2D.SpriteAtlasAsset.Remove.md) | Removes objects from the Atlas's packable objects list. |
| [SetIsVariant](U2D.SpriteAtlasAsset.SetIsVariant.md) | Sets whether this Sprite Atlas is a Variant or not. |
| [SetMasterAtlas](U2D.SpriteAtlasAsset.SetMasterAtlas.md) | Sets an Atlas to be the Master Atlas. |
| [SetScriptablePacker](U2D.SpriteAtlasAsset.SetScriptablePacker.md) | Sets the ScriptablePacker ScriptableObject to SpriteAtlasAsset so custom packing can be implemented. |

### Static Methods

| Method | Description |
| --- | --- |
| [Load](U2D.SpriteAtlasAsset.Load.md) | Loads SpriteAtlasAsset at the given path. File extension of SpriteAtlasAsset is \*.spriteatlasv2. |
| [Save](U2D.SpriteAtlasAsset.Save.md) | Saves SpriteAtlasAsset to disk. File extension of SpriteAtlasAsset is \*.spriteatlasv2. |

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
