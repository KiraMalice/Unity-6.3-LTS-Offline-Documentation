---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tile.html"
source_sha256: c8fef66aa936f529cb68642aa2350611da9be6ab28c419fa4586efa2f0a92228
---

# Tile

class in
UnityEngine.Tilemaps

/

Inherits from:[Tilemaps.TileBase](Tilemaps.TileBase.md)

/

Implemented in:[UnityEngine.TilemapModule](UnityEngine.TilemapModule.md)

## Declaration

```csharp

```

### Description

Class for a default tile in the [Tilemap](Tilemaps.Tilemap.md).

This inherits from [TileBase](Tilemaps.TileBase.md) and represents a default tile to be placed in a [Tilemap](Tilemaps.Tilemap.md). It implements [TileBase.GetTileData](Tilemaps.TileBase.GetTileData.md) for simple rendering of a [Sprite](Sprite.md) in the tile map.

### Properties

| Property | Description |
| --- | --- |
| [color](Tilemaps.Tile-color.md) | Color of the Tile. |
| [flags](Tilemaps.Tile-flags.md) | TileFlags of the Tile. |
| [gameObject](Tilemaps.Tile-gameObject.md) | GameObject of the Tile. |
| [sprite](Tilemaps.Tile-sprite.md) | Sprite to be rendered at the Tile. |
| [transform](Tilemaps.Tile-transform.md) | Transform matrix of the Tile. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetTileData](Tilemaps.Tile.GetTileData.md) | Retrieves the tile rendering data for the Tile. |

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
| [GetTileAnimationData](Tilemaps.TileBase.GetTileAnimationData.md) | Retrieves any tile animation data from the scripted tile. |
| [RefreshTile](Tilemaps.TileBase.RefreshTile.md) | This method is called when the tile is refreshed. |
| [StartUp](Tilemaps.TileBase.StartUp.md) | StartUp is called on the first frame of the running Scene. |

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
| [CreateInstance](ScriptableObject.CreateInstance.md) | Creates an instance of a scriptable object. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |

### Messages

| Message | Description |
| --- | --- |
| [Awake](ScriptableObject.Awake.md) | Called when an instance of ScriptableObject is created. |
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnDisable](ScriptableObject.OnDisable.md) | This function is called when the scriptable object goes out of scope. |
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
