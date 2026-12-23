---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.html"
source_sha256: 5580994c51345b450bbfa8b7102fbe98705b922ea5c9f00d4a2b7195661a15e4
---

# TerrainData

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.TerrainModule](UnityEngine.TerrainModule.md)

## Declaration

```csharp

```

### Description

The TerrainData class stores heightmaps, detail mesh positions, tree instances, and terrain texture alpha maps.

The [Terrain](Terrain.md) component links to the terrain data and renders it.

### Static Properties

| Property | Description |
| --- | --- |
| [AlphamapTextureName](TerrainData.AlphamapTextureName.md) | The name for the Terrain alpha map textures. |
| [HolesTextureName](TerrainData.HolesTextureName.md) | The name for the Terrain holes Texture. |

### Properties

| Property | Description |
| --- | --- |
| [alphamapHeight](TerrainData-alphamapHeight.md) | Height of the alpha map. (Read only.) |
| [alphamapLayers](TerrainData-alphamapLayers.md) | Number of alpha map layers. |
| [alphamapResolution](TerrainData-alphamapResolution.md) | The size of the alpha map in texels for either the width or the height. |
| [alphamapTextureCount](TerrainData-alphamapTextureCount.md) | Returns the number of alphamap textures. |
| [alphamapTextures](TerrainData-alphamapTextures.md) | Alpha map textures used by the Terrain. Used by Terrain Inspector for undo. |
| [alphamapWidth](TerrainData-alphamapWidth.md) | Width of the alpha map. |
| [baseMapResolution](TerrainData-baseMapResolution.md) | Resolution of the base map used for rendering far patches on the terrain. |
| [bounds](TerrainData-bounds.md) | The local bounding box of the TerrainData object. |
| [detailHeight](TerrainData-detailHeight.md) | The resolution of the detail data stored in TerrainData. |
| [detailPatchCount](TerrainData-detailPatchCount.md) | The number of patches along a terrain tile edge. This is squared to make a grid of patches. |
| [detailPrototypes](TerrainData-detailPrototypes.md) | Contains the detail texture/meshes that the Terrain has. |
| [detailResolution](TerrainData-detailResolution.md) | Detail Resolution of the TerrainData. |
| [detailResolutionPerPatch](TerrainData-detailResolutionPerPatch.md) | Detail Resolution of each patch. A larger value will decrease the number of batches used by detail objects. |
| [detailScatterMode](TerrainData-detailScatterMode.md) | Additional resources: DetailScatterMode |
| [detailWidth](TerrainData-detailWidth.md) | The resolution of the detail data stored in TerrainData. |
| [enableHolesTextureCompression](TerrainData-enableHolesTextureCompression.md) | Enable the Terrain holes Texture compression. |
| [heightmapResolution](TerrainData-heightmapResolution.md) | The size of the heightmap in texels for both the width and height. When setting the heightmap resolution, Unity clamps the value to one of 33, 65, 129, 257, 513, 1025, 2049, or 4097. |
| [heightmapScale](TerrainData-heightmapScale.md) | Returns a Vector3 where the x and z components are the size of each heightmap sample (i.e. the space between two neighboring heightmap samples), and the y component is the entire Terrain's height range in world space. |
| [heightmapTexture](TerrainData-heightmapTexture.md) | Returns the heightmap texture. |
| [holesResolution](TerrainData-holesResolution.md) | Returns the Terrain holes resolution for both the data and the Texture. |
| [holesTexture](TerrainData-holesTexture.md) | Returns the Terrain holes Texture. |
| [maxDetailScatterPerRes](TerrainData-maxDetailScatterPerRes.md) | The maximum value of each sample in the detail map of the terrain data. |
| [size](TerrainData-size.md) | The total size in world units of the terrain: width, height, and length. |
| [terrainLayers](TerrainData-terrainLayers.md) | Retrieves the terrain layers used by the current terrain. |
| [treeInstanceCount](TerrainData-treeInstanceCount.md) | Returns the number of tree instances. |
| [treeInstances](TerrainData-treeInstances.md) | Contains the current trees placed in the terrain. |
| [treePrototypes](TerrainData-treePrototypes.md) | The list of TreePrototypes available in the inspector. |
| [wavingGrassAmount](TerrainData-wavingGrassAmount.md) | Amount of waving grass in the terrain. |
| [wavingGrassSpeed](TerrainData-wavingGrassSpeed.md) | Speed of the waving grass. |
| [wavingGrassStrength](TerrainData-wavingGrassStrength.md) | Strength of the waving grass in the terrain. |
| [wavingGrassTint](TerrainData-wavingGrassTint.md) | Color of the waving grass that the terrain has. |

### Public Methods

| Method | Description |
| --- | --- |
| [ComputeDetailCoverage](TerrainData.ComputeDetailCoverage.md) | This function computes and returns the coverage (how many instances fit in a square unit) of a detail prototype, given its index. |
| [ComputeDetailInstanceTransforms](TerrainData.ComputeDetailInstanceTransforms.md) | This function computes and returns an array of detail object transforms for the specified patch and the specified prototype. You can use this function to retrieve the exact same transform data the Unity engine uses for detail rendering. |
| [CopyActiveRenderTextureToHeightmap](TerrainData.CopyActiveRenderTextureToHeightmap.md) | Copies the specified part of the active RenderTexture to the Terrain heightmap texture. |
| [CopyActiveRenderTextureToTexture](TerrainData.CopyActiveRenderTextureToTexture.md) | Copies the specified part of the active RenderTexture to the Terrain texture. |
| [DirtyHeightmapRegion](TerrainData.DirtyHeightmapRegion.md) | Marks the specified part of the heightmap as dirty. |
| [DirtyTextureRegion](TerrainData.DirtyTextureRegion.md) | Marks the specified part of the Terrain texture as dirty. |
| [GetAlphamaps](TerrainData.GetAlphamaps.md) | Returns the alpha map at a position x, y given a width and height. |
| [GetAlphamapTexture](TerrainData.GetAlphamapTexture.md) | Returns the alphamap texture at the specified index. |
| [GetClampedDetailPatches](TerrainData.GetClampedDetailPatches.md) | Returns an array of detail patches, which are each identified by X-Z coordinates. Detail objects in the patches are clamped to the maximum count. |
| [GetDetailLayer](TerrainData.GetDetailLayer.md) | Returns a 2D array of the detail object density (i.e. the number of detail objects for this layer) in the specific location. |
| [GetHeight](TerrainData.GetHeight.md) | Calculates the height in world space units of a point on the heightmap. x and y are pixel coordinates in the heightmap, and the returned value does not take into account the heightmap's position. |
| [GetHeights](TerrainData.GetHeights.md) | Gets an array of heightmap samples. |
| [GetHoles](TerrainData.GetHoles.md) | Gets an array of Terrain holes samples. |
| [GetInterpolatedHeight](TerrainData.GetInterpolatedHeight.md) | Gets an interpolated height at a point x,y. The x and y coordinates are clamped to [0, 1]. |
| [GetInterpolatedHeights](TerrainData.GetInterpolatedHeights.md) | Gets an array of terrain height values using the normalized x,y coordinates. |
| [GetInterpolatedNormal](TerrainData.GetInterpolatedNormal.md) | Get an interpolated normal vector at a given location on the heightmap. |
| [GetMaximumHeightError](TerrainData.GetMaximumHeightError.md) | Returns an array of tesselation maximum height error values per renderable terrain patch. The returned array can be modified and passed to OverrideMaximumHeightError. |
| [GetPatchMinMaxHeights](TerrainData.GetPatchMinMaxHeights.md) | Returns an array of min max height values for all the renderable patches in a terrain. The returned array can be modified and then passed to OverrideMinMaxPatchHeights. |
| [GetSteepness](TerrainData.GetSteepness.md) | Gets the gradient of the terrain at point (x,y). The gradient's value is always positive. |
| [GetSupportedLayers](TerrainData.GetSupportedLayers.md) | Returns an array of all supported detail layer indices in the area. |
| [GetTreeInstance](TerrainData.GetTreeInstance.md) | Gets the tree instance at the specified index. It is used as a faster version of treeInstances[index] as this function doesn't create the entire tree instances array. |
| [IsHole](TerrainData.IsHole.md) | Gets whether a certain point at x,y is a hole. |
| [OverrideMaximumHeightError](TerrainData.OverrideMaximumHeightError.md) | Override the maximum tessellation height error with user provided values. Note that the overriden values get reset when the terrain resolution is changed and stays unchanged when the terrain heightmap is painted or changed via script. |
| [OverrideMinMaxPatchHeights](TerrainData.OverrideMinMaxPatchHeights.md) | Override the minimum and maximum patch heights for every renderable terrain patch. Note that the overriden values get reset when the terrain resolution is changed and stays unchanged when the terrain heightmap is painted or changed via script. |
| [RefreshPrototypes](TerrainData.RefreshPrototypes.md) | Reloads all the values of the available prototypes (ie, detail mesh assets) in the TerrainData Object. |
| [RemoveDetailPrototype](TerrainData.RemoveDetailPrototype.md) | Removes the detail prototype at the specified index. |
| [SetAlphamaps](TerrainData.SetAlphamaps.md) | Assign all splat values in the given map area. |
| [SetBaseMapDirty](TerrainData.SetBaseMapDirty.md) | Marks the terrain data as dirty to trigger an update of the terrain basemap texture. |
| [SetDetailLayer](TerrainData.SetDetailLayer.md) | Sets the detail layer density map. |
| [SetDetailResolution](TerrainData.SetDetailResolution.md) | Sets the resolution of the detail map. |
| [SetDetailScatterMode](TerrainData.SetDetailScatterMode.md) | Sets the DetailScatterMode. |
| [SetHeights](TerrainData.SetHeights.md) | Sets an array of heightmap samples. |
| [SetHeightsDelayLOD](TerrainData.SetHeightsDelayLOD.md) | Sets an array of heightmap samples. |
| [SetHoles](TerrainData.SetHoles.md) | Sets an array of Terrain holes samples. |
| [SetHolesDelayLOD](TerrainData.SetHolesDelayLOD.md) | Sets an array of Terrain holes samples. |
| [SetTerrainLayersRegisterUndo](TerrainData.SetTerrainLayersRegisterUndo.md) | This function sets the terrainLayers property, and in addition, registers the action to the Editor's undo stack. |
| [SetTreeInstance](TerrainData.SetTreeInstance.md) | Sets the tree instance with new parameters at the specified index. However, you cannot change TreeInstance.prototypeIndex and TreeInstance.position. If you change them, the method throws an ArgumentException. |
| [SetTreeInstances](TerrainData.SetTreeInstances.md) | Sets the Tree Instance array, and optionally snaps Trees onto the surface of the Terrain heightmap. |
| [SyncHeightmap](TerrainData.SyncHeightmap.md) | Performs synchronization queued by previous calls to CopyActiveRenderTextureToHeightmap and DirtyHeightmapRegion, which makes the height data and LOD data used for tessellation up to date. |
| [SyncTexture](TerrainData.SyncTexture.md) | Performs synchronization queued by previous calls to CopyActiveRenderTextureToTexture and DirtyTextureRegion, which makes CPU data of the Terrain textures up to date. |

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
