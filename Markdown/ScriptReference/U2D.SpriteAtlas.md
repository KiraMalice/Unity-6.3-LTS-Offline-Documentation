---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlas.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlas.html"
source_sha256: a883b004a1f1fdd8f11ed342c111e4482885ca958950ee9a4726e77782a9d402
---

# SpriteAtlas

class in
UnityEngine.U2D

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Sprite Atlas is an asset created within Unity. It is part of the built-in sprite packing solution.

A Sprite Atlas stores a list of packable assets. A packable asset is either a [Sprite](Sprite.md), [Texture2D](Texture2D.md) of [TextureImporterType.Sprite](TextureImporterType.Sprite.md) or Folder. Before the packing process begins, these packable assets will be grouped and traversed to gather all the sprites from them. These will be used in the packing process. At runtime, these sprites can be enumerated via the Sprite Atlas (Additional resources: [SpriteAtlas.GetSprites](U2D.SpriteAtlas.GetSprites.md)).  
  
It also provides dedicated texture settings in the inspector for the packed texture. The original texture settings of the sprite will have no effect on the packed texture.  
  
By default, Sprite Atlas will be referenced by the sprite and be available at runtime. This means that the sprite will be able to acquire the packed texture from the Sprite Atlas when loaded. A Sprite can be loaded without referencing any Sprite Atlas. A Sprite loaded this way will render as invisible since there is no texture. A reference to a Sprite Atlas can be added later. Additional resources: [SpriteAtlasManager](U2D.SpriteAtlasManager.md).  
  
Sprite Atlas variants can be created by assigning another Sprite Atlas object as the master. Variants will not repack a new texture from the packable list. Instead of this, variants will duplicate the master's packed texture and downscale it according to a user-defined ratio and save this scaled texture.

### Properties

| Property | Description |
| --- | --- |
| [isVariant](U2D.SpriteAtlas-isVariant.md) | Return true if this SpriteAtlas is a variant. |
| [spriteCount](U2D.SpriteAtlas-spriteCount.md) | Get the total number of Sprite packed into this atlas. |
| [tag](U2D.SpriteAtlas-tag.md) | Get the tag of this SpriteAtlas. |

### Public Methods

| Method | Description |
| --- | --- |
| [CanBindTo](U2D.SpriteAtlas.CanBindTo.md) | Return true if Sprite is packed into this SpriteAtlas. |
| [GetSprite](U2D.SpriteAtlas.GetSprite.md) | Clone the first Sprite in this atlas that matches the name packed in this atlas and return it. |
| [GetSprites](U2D.SpriteAtlas.GetSprites.md) | Clone all the Sprite in this atlas and fill them into the supplied array. |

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
