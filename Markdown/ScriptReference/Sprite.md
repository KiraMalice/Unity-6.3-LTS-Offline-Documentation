---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprite.html"
source_sha256: 6e253bde505250ccb58d17cb417e589194e9254ebfb308a0d6ae308741f6ad5f
---

# Sprite

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-Sprite.md "Go to Sprite Component in the Manual")

## Declaration

```csharp

```

### Description

Represents a Sprite object for use in 2D gameplay.

*Sprites* are 2D graphic objects used for characters, props, projectiles and other elements of 2D gameplay. The graphics are obtained from bitmap images - [Texture2D](Texture2D.md). The Sprite class primarily identifies the section of the image that should be used for a specific Sprite. This information can then be used by a SpriteRenderer component on a GameObject to actually display the graphic.  
  
Additional resources: [SpriteRenderer](SpriteRenderer.md) class.

### Properties

| Property | Description |
| --- | --- |
| [associatedAlphaSplitTexture](Sprite-associatedAlphaSplitTexture.md) | Returns the Texture that contains the alpha channel from the source Texture. Unity generates this Texture under the hood for Sprites that have alpha in the source, and need to be compressed using techniques like ETC1.Returns NULL if there is no associated alpha Texture for the source Sprite. This is the case if the Sprite has not been setup to use ETC1 compression. |
| [border](Sprite-border.md) | Returns the border sizes of the Sprite. |
| [bounds](Sprite-bounds.md) | Bounds of the Sprite, specified by its center and extents in world space units. |
| [packed](Sprite-packed.md) | Returns true if this Sprite is packed in an atlas. |
| [packingMode](Sprite-packingMode.md) | If Sprite is packed (see Sprite.packed), returns its SpritePackingMode. |
| [packingRotation](Sprite-packingRotation.md) | If Sprite is packed (see Sprite.packed), returns its SpritePackingRotation. |
| [pivot](Sprite-pivot.md) | Location of the Sprite's pivot point in the Rect on the original Texture, specified in pixels. |
| [pixelsPerUnit](Sprite-pixelsPerUnit.md) | The number of pixels in the Sprite that correspond to one unit in world space. (Read Only) |
| [rect](Sprite-rect.md) | Location of the Sprite on the original Texture, specified in pixels. |
| [spriteAtlasTextureScale](Sprite-spriteAtlasTextureScale.md) | The Variant scale of Texture used by the Sprite. This is useful to check when a Variant SpriteAtlas is being used by Sprites. |
| [texture](Sprite-texture.md) | Get the reference to the used Texture. If packed this will point to the atlas, if not packed will point to the source Sprite. |
| [textureRect](Sprite-textureRect.md) | Get the rectangle this Sprite uses on its Texture. Raises an exception if this Sprite is tightly packed in an atlas. |
| [textureRectOffset](Sprite-textureRectOffset.md) | Gets the offset of the rectangle this Sprite uses on its Texture to the original Sprite bounds. If Sprite mesh type is FullRect, offset is zero. |
| [triangles](Sprite-triangles.md) | Returns a copy of the array containing Sprite mesh triangles. |
| [uv](Sprite-uv.md) | The base Texture coordinates of the Sprite mesh. |
| [vertices](Sprite-vertices.md) | Returns a copy of the array containing Sprite mesh vertex positions. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddScriptableObject](Sprite.AddScriptableObject.md) | Adds a ScriptableObject reference to the sprite. |
| [GetPhysicsShape](Sprite.GetPhysicsShape.md) | Gets a physics shape from the Sprite by its index. |
| [GetPhysicsShapeCount](Sprite.GetPhysicsShapeCount.md) | The number of physics shapes for the Sprite. |
| [GetPhysicsShapePointCount](Sprite.GetPhysicsShapePointCount.md) | Retrieves the number of points in the selected physics shape for the sprite. |
| [GetScriptableObjects](Sprite.GetScriptableObjects.md) | Retrieves an array of ScriptableObject referenced by the sprite. |
| [GetScriptableObjectsCount](Sprite.GetScriptableObjectsCount.md) | Gets the number of ScriptableObject that the sprite references. |
| [GetSecondaryTextureCount](Sprite.GetSecondaryTextureCount.md) | Gets the number of Secondary Textures that the Sprite is using. |
| [GetSecondaryTextures](Sprite.GetSecondaryTextures.md) | Retrieves an array of SecondarySpriteTexture used by the Sprite. |
| [OverrideGeometry](Sprite.OverrideGeometry.md) | Sets up new Sprite geometry. |
| [OverridePhysicsShape](Sprite.OverridePhysicsShape.md) | Sets up a new Sprite physics shape. |
| [RemoveScriptableObjectAt](Sprite.RemoveScriptableObjectAt.md) | Removes the ScriptableObject reference from the sprite. |
| [SetScriptableObjectAt](Sprite.SetScriptableObjectAt.md) | Replace the ScriptableObject reference from the sprite. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](Sprite.Create.md) | Create a new Sprite object. |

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
