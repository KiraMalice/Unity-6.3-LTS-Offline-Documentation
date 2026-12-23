---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.html"
source_sha256: 86daab356dd0010b834de9b49e15d81c2d71a1da3620f2558c4cbf5b14ee65a9
---

# Tilemap

class in
UnityEngine.Tilemaps

/

Inherits from:[GridLayout](GridLayout.md)

/

Implemented in:[UnityEngine.TilemapModule](UnityEngine.TilemapModule.md)

## Declaration

```csharp

```

### Description

The Tilemap stores [Sprite](Sprite.md)s in a layout marked by a [Grid](Grid.md) component.

### Properties

| Property | Description |
| --- | --- |
| [animationFrameRate](Tilemaps.Tilemap-animationFrameRate.md) | The frame rate for all Tile animations in the Tilemap. |
| [cellBounds](Tilemaps.Tilemap-cellBounds.md) | Returns the boundaries of the Tilemap in cell size. |
| [color](Tilemaps.Tilemap-color.md) | The color of the Tilemap layer. |
| [editorPreviewOrigin](Tilemaps.Tilemap-editorPreviewOrigin.md) | The origin of the Tilemap in cell position inclusive of editor preview Tiles. |
| [editorPreviewSize](Tilemaps.Tilemap-editorPreviewSize.md) | The size of the Tilemap in cells inclusive of editor preview Tiles. |
| [layoutGrid](Tilemaps.Tilemap-layoutGrid.md) | Gets the Grid associated with this Tilemap. |
| [localBounds](Tilemaps.Tilemap-localBounds.md) | Returns the boundaries of the Tilemap in local space size. |
| [orientation](Tilemaps.Tilemap-orientation.md) | Orientation of the Tiles in the Tilemap. |
| [orientationMatrix](Tilemaps.Tilemap-orientationMatrix.md) | Orientation Matrix of the orientation of the Tiles in the Tilemap. |
| [origin](Tilemaps.Tilemap-origin.md) | The origin of the Tilemap in cell position. |
| [size](Tilemaps.Tilemap-size.md) | The size of the Tilemap in cells. |
| [tileAnchor](Tilemaps.Tilemap-tileAnchor.md) | Gets the anchor point of Tiles in the Tilemap. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddTileAnimationFlags](Tilemaps.Tilemap.AddTileAnimationFlags.md) | Adds the TileAnimationFlags onto the Tile at the given position. |
| [AddTileFlags](Tilemaps.Tilemap.AddTileFlags.md) | Adds the TileFlags onto the Tile at the given position. |
| [BoxFill](Tilemaps.Tilemap.BoxFill.md) | Does a box fill with the given Tile on the Tilemap. Starts from given coordinates and fills the limits from start to end (inclusive). |
| [ClearAllEditorPreviewTiles](Tilemaps.Tilemap.ClearAllEditorPreviewTiles.md) | Clears all editor preview Tiles that are placed in the Tilemap. |
| [ClearAllTiles](Tilemaps.Tilemap.ClearAllTiles.md) | Clears all Tiles that are placed in the Tilemap. |
| [CompressBounds](Tilemaps.Tilemap.CompressBounds.md) | Compresses the origin and size of the Tilemap to bounds where Tiles exist. |
| [ContainsTile](Tilemaps.Tilemap.ContainsTile.md) | Returns true if the Tilemap contains the given Tile. Returns false if not. |
| [DeleteCells](Tilemaps.Tilemap.DeleteCells.md) | Removes cells from within the Tilemap's bounds. |
| [EditorPreviewBoxFill](Tilemaps.Tilemap.EditorPreviewBoxFill.md) | Does an editor preview of a box fill with the given Tile on the Tilemap. Starts from given coordinates and fills the limits from start to end (inclusive). |
| [EditorPreviewFloodFill](Tilemaps.Tilemap.EditorPreviewFloodFill.md) | Does an editor preview of a flood fill with the given Tile to place. on the Tilemap starting from the given coordinates. |
| [FloodFill](Tilemaps.Tilemap.FloodFill.md) | Does a flood fill with the given Tile to place. on the Tilemap starting from the given coordinates. |
| [GetAnimationFrame](Tilemaps.Tilemap.GetAnimationFrame.md) | Retrieves the current animation frame for a Tile at the given position. |
| [GetAnimationFrameCount](Tilemaps.Tilemap.GetAnimationFrameCount.md) | Retrieves the number of animation frames for a Tile at the given position. |
| [GetAnimationTime](Tilemaps.Tilemap.GetAnimationTime.md) | Retrieves the current running animation time for a Tile at the given position. |
| [GetCellCenterLocal](Tilemaps.Tilemap.GetCellCenterLocal.md) | Gets the logical center coordinate of a Grid cell in local space. The logical center for a cell of the Tilemap is defined by the Tile Anchor of the Tilemap. |
| [GetCellCenterWorld](Tilemaps.Tilemap.GetCellCenterWorld.md) | Gets the logical center coordinate of a Grid cell in world space. The logical center for a cell of the Tilemap is defined by the Tile Anchor of the Tilemap. |
| [GetColliderType](Tilemaps.Tilemap.GetColliderType.md) | Gets the Collider type of a Tile given the XYZ coordinates of a cell in the Tilemap. |
| [GetColor](Tilemaps.Tilemap.GetColor.md) | Gets the Color of a Tile given the XYZ coordinates of a cell in the Tilemap. |
| [GetEditorPreviewColor](Tilemaps.Tilemap.GetEditorPreviewColor.md) | Gets the Color of an editor preview Tile given the XYZ coordinates of a cell in the Tilemap. |
| [GetEditorPreviewSprite](Tilemaps.Tilemap.GetEditorPreviewSprite.md) | Gets the Sprite used in an editor preview Tile given the XYZ coordinates of a cell in the Tilemap. |
| [GetEditorPreviewTile](Tilemaps.Tilemap.GetEditorPreviewTile.md) | Gets the editor preview Tile at the given XYZ coordinates of a cell in the Tilemap. |
| [GetEditorPreviewTileFlags](Tilemaps.Tilemap.GetEditorPreviewTileFlags.md) | Gets the TileFlags of the editor preview Tile at the given position. |
| [GetEditorPreviewTransformMatrix](Tilemaps.Tilemap.GetEditorPreviewTransformMatrix.md) | Gets the transform matrix of an editor preview Tile given the XYZ coordinates of a cell in the Tilemap. |
| [GetInstantiatedObject](Tilemaps.Tilemap.GetInstantiatedObject.md) | Gets the GameObject instantiated by a Tile given the XYZ coordinates of a cell in the Tilemap. |
| [GetObjectToInstantiate](Tilemaps.Tilemap.GetObjectToInstantiate.md) | Gets the GameObject which will be instantiated by a Tile given the XYZ coordinates of a cell in the Tilemap. |
| [GetSprite](Tilemaps.Tilemap.GetSprite.md) | Gets the Sprite used in a Tile given the XYZ coordinates of a cell in the Tilemap. |
| [GetTile](Tilemaps.Tilemap.GetTile.md) | Gets the Tile at the given XYZ coordinates of a cell in the Tilemap. |
| [GetTileAnimationFlags](Tilemaps.Tilemap.GetTileAnimationFlags.md) | Gets the TileAnimationFlags of the Tile at the given position. |
| [GetTileFlags](Tilemaps.Tilemap.GetTileFlags.md) | Gets the TileFlags of the Tile at the given position. |
| [GetTilesBlock](Tilemaps.Tilemap.GetTilesBlock.md) | Retrieves an array of Tiles with the given bounds. |
| [GetTilesBlockNonAlloc](Tilemaps.Tilemap.GetTilesBlockNonAlloc.md) | Retrieves an array of Tiles with the given bounds. |
| [GetTilesRangeCount](Tilemaps.Tilemap.GetTilesRangeCount.md) | Retrieves the number of Tiles within the given range, inclusive of the Cells at both the starting position and the ending positions. This method begins at the given starting position and iterates through all available Z Positions, then iterates through the X and Y positions until it reaches the ending position. |
| [GetTilesRangeNonAlloc](Tilemaps.Tilemap.GetTilesRangeNonAlloc.md) | Retrieves an array of Tiles within the given range, inclusive of the Cells at both the starting position and the ending positions. This method begins at the given starting position and iterates through all available Z Positions, then iterates through the X and Y positions until it reaches the ending position. |
| [GetTransformMatrix](Tilemaps.Tilemap.GetTransformMatrix.md) | Gets the transform matrix of a Tile given the XYZ coordinates of a cell in the Tilemap. |
| [GetUsedSpritesCount](Tilemaps.Tilemap.GetUsedSpritesCount.md) | Gets the total number of different Sprites used in the Tilemap. |
| [GetUsedSpritesNonAlloc](Tilemaps.Tilemap.GetUsedSpritesNonAlloc.md) | Fills the given array with the total number of different Sprites used in the Tilemap and returns the number of Sprites filled. |
| [GetUsedTilesCount](Tilemaps.Tilemap.GetUsedTilesCount.md) | Gets the total number of different Tiles used in the Tilemap. |
| [GetUsedTilesNonAlloc](Tilemaps.Tilemap.GetUsedTilesNonAlloc.md) | Fills the given array with the total number of different Tiles used in the Tilemap and returns the number of Tiles filled. |
| [HasEditorPreviewTile](Tilemaps.Tilemap.HasEditorPreviewTile.md) | Returns whether there is an editor preview Tile at the position. |
| [HasTile](Tilemaps.Tilemap.HasTile.md) | Returns whether there is a Tile at the position. |
| [InsertCells](Tilemaps.Tilemap.InsertCells.md) | Inserts cells into the Tilemap. |
| [RefreshAllTiles](Tilemaps.Tilemap.RefreshAllTiles.md) | Refreshes all Tiles in the Tilemap. The Tilemap will retrieve the rendering data, animation data and other data for all tiles and update all relevant components. |
| [RefreshTile](Tilemaps.Tilemap.RefreshTile.md) | Refreshes a Tile at the given XYZ coordinates of a cell in the Tilemap. |
| [RemoveTileAnimationFlags](Tilemaps.Tilemap.RemoveTileAnimationFlags.md) | Removes the TileAnimationFlags from the Tile at the given position. |
| [RemoveTileFlags](Tilemaps.Tilemap.RemoveTileFlags.md) | Removes the TileFlags from the Tile at the given position. |
| [ResizeBounds](Tilemaps.Tilemap.ResizeBounds.md) | Resizes Tiles in the Tilemap to bounds defined by origin and size. |
| [SetAnimationFrame](Tilemaps.Tilemap.SetAnimationFrame.md) | Sets the current animation frame for a Tile at the given position. |
| [SetAnimationTime](Tilemaps.Tilemap.SetAnimationTime.md) | Sets the running animation time for a Tile at the given position. |
| [SetColliderType](Tilemaps.Tilemap.SetColliderType.md) | Sets the Collider type of a Tile given the XYZ coordinates of a cell in the Tilemap. |
| [SetColor](Tilemaps.Tilemap.SetColor.md) | Sets the color of a Tile given the XYZ coordinates of a cell in the Tilemap. |
| [SetEditorPreviewColor](Tilemaps.Tilemap.SetEditorPreviewColor.md) | Sets the color of an editor preview Tile given the XYZ coordinates of a cell in the Tilemap. |
| [SetEditorPreviewTile](Tilemaps.Tilemap.SetEditorPreviewTile.md) | Sets an editor preview Tile given the XYZ coordinates of a cell in the Tilemap. |
| [SetEditorPreviewTransformMatrix](Tilemaps.Tilemap.SetEditorPreviewTransformMatrix.md) | Sets the transform matrix of an editor preview Tile given the XYZ coordinates of a cell in the Tilemap. |
| [SetTile](Tilemaps.Tilemap.SetTile.md) | Sets a Tile at the given XYZ coordinates of a cell in the Tilemap. |
| [SetTileAnimationFlags](Tilemaps.Tilemap.SetTileAnimationFlags.md) | Sets the TileAnimationFlags onto the Tile at the given position. |
| [SetTileFlags](Tilemaps.Tilemap.SetTileFlags.md) | Sets the TileFlags onto the Tile at the given position. |
| [SetTiles](Tilemaps.Tilemap.SetTiles.md) | Sets an array of Tiles at the given XYZ coordinates of the corresponding cells in the Tilemap. |
| [SetTilesBlock](Tilemaps.Tilemap.SetTilesBlock.md) | Fills bounds with array of Tiles. |
| [SetTransformMatrix](Tilemaps.Tilemap.SetTransformMatrix.md) | Sets the transform matrix of a Tile given the XYZ coordinates of a cell in the Tilemap. |
| [SwapTile](Tilemaps.Tilemap.SwapTile.md) | Swaps all existing Tiles of changeTile to newTile and refreshes all the swapped Tiles. |

### Events

| Event | Description |
| --- | --- |
| [loopEndedForTileAnimation](Tilemaps.Tilemap-loopEndedForTileAnimation.md) | Callback when Tiles on a Tilemap have reached the end of their loop for their Tile Animation. |
| [tilemapPositionsChanged](Tilemaps.Tilemap-tilemapPositionsChanged.md) | Callback when Tiles on a Tilemap have changed. |
| [tilemapTileChanged](Tilemaps.Tilemap-tilemapTileChanged.md) | Callback when Tiles on a Tilemap have changed. |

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
| [cellGap](GridLayout-cellGap.md) | The size of the gap between each cell in the layout. |
| [cellLayout](GridLayout-cellLayout.md) | Cell shape and packing that this layout uses when converting between cell and local space. |
| [cellSize](GridLayout-cellSize.md) | The size of each cell in the layout. |
| [cellSwizzle](GridLayout-cellSwizzle.md) | Cell swizzle order that this layout applies when converting cell positions to local space. |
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
| [CellToLocal](GridLayout.CellToLocal.md) | Converts a cell position to local position space. |
| [CellToLocalInterpolated](GridLayout.CellToLocalInterpolated.md) | Converts an interpolated cell position in floats to local position space. |
| [CellToWorld](GridLayout.CellToWorld.md) | Converts a cell position to world position space. |
| [GetBoundsLocal](GridLayout.GetBoundsLocal.md) | Returns the local bounds for a cell at the location. |
| [GetLayoutCellCenter](GridLayout.GetLayoutCellCenter.md) | Get the default center coordinate of a cell for the set layout of the Grid. |
| [LocalToCell](GridLayout.LocalToCell.md) | Converts a local position to cell position. |
| [LocalToCellInterpolated](GridLayout.LocalToCellInterpolated.md) | Converts a local position to cell position. |
| [LocalToWorld](GridLayout.LocalToWorld.md) | Converts a local position to world position. |
| [WorldToCell](GridLayout.WorldToCell.md) | Converts a world position to cell position. |
| [WorldToLocal](GridLayout.WorldToLocal.md) | Converts a world position to local position. |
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
