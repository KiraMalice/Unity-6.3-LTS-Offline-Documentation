---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.html"
source_sha256: ad65e5ff3519d3735d1ed2e73a0e8f3bd2f787d7c51bcba50a327703689e11ac
---

# PaintContext

class in
UnityEngine.TerrainTools

/

Implemented in:[UnityEngine.TerrainModule](UnityEngine.TerrainModule.md)

## Declaration

```csharp

```

### Description

The context for a paint operation that may span multiple connected Terrain tiles.

This class is used to apply an edit operation to an area of Terrain that may span multiple Terrain tiles.
A PaintContext may be used to edit heightmap or splatmap data, and may also be used to gather normal data in read-only mode (you cannot write to normals, because they are derived from the heightmap).  
  
A PaintContext will calculate the relevant regions on each Terrain, and collect the original data into a single sourceRenderTarget.
Your edit operation can then read from sourcerenderTarget, and write the modified data to destinationRenderTarget.
Once you have applied your edit operation, the PaintContext can also write the modified data in destinationRenderTarget back to each Terrain, ensuring no seams between them.  
  
The simplest way to use a PaintContext is through the helper functions in TerrainPaintUtility:  
[TerrainPaintUtility.BeginPaintHeightmap](TerrainTools.TerrainPaintUtility.BeginPaintHeightmap.md), [TerrainPaintUtility.EndPaintHeightmap](TerrainTools.TerrainPaintUtility.EndPaintHeightmap.md), [TerrainPaintUtility.BeginPaintTexture](TerrainTools.TerrainPaintUtility.BeginPaintTexture.md), [TerrainPaintUtility.EndPaintTexture](TerrainTools.TerrainPaintUtility.EndPaintTexture.md), [TerrainPaintUtility.CollectNormals](TerrainTools.TerrainPaintUtility.CollectNormals.md) and [TerrainPaintUtility.ReleaseContextResources](TerrainTools.TerrainPaintUtility.ReleaseContextResources.md).  
  
You can also use PaintContext more directly through its member functions. In general, they are used in the following order:  
1) Constructor, [PaintContext.CreateFromBounds](TerrainTools.PaintContext.CreateFromBounds.md) - Construct a PaintContext with a target Terrain and a region to edit  
2) [PaintContext.CreateRenderTargets](TerrainTools.PaintContext.CreateRenderTargets.md) - Create the source and destination RenderTargets  
3) [PaintContext.GatherHeightmap](TerrainTools.PaintContext.GatherHeightmap.md), [PaintContext.GatherAlphamap](TerrainTools.PaintContext.GatherAlphamap.md), [PaintContext.GatherNormals](TerrainTools.PaintContext.GatherNormals.md) - Read from Terrain tiles into sourceRenderTarget  
4) Apply editing operations, reading from sourceRenderTarget, and writing to destinationRenderTarget  
5) [PaintContext.ScatterHeightmap](TerrainTools.PaintContext.ScatterHeightmap.md), [PaintContext.ScatterAlphamap](TerrainTools.PaintContext.ScatterAlphamap.md) - Write from destinationRenderTarget into Terrain tiles (optional)  
6) [PaintContext.Cleanup](TerrainTools.PaintContext.Cleanup.md) - Destroy RenderTarget resources (required if you call CreateRenderTargets)  
7) [PaintContext.ApplyDelayedActions](TerrainTools.PaintContext.ApplyDelayedActions.md) - Apply any delayed actions that perform expensive updates  
  
  
 Additional resources: [TerrainPaintTool<T0>](TerrainTools.TerrainPaintTool_1.md)

### Static Properties

| Property | Description |
| --- | --- |
| [kNormalizedHeightScale](TerrainTools.PaintContext-kNormalizedHeightScale.md) | Unity uses this value internally to transform a [0, 1] height value to a texel value, which is stored in TerrainData.heightmapTexture. |

### Properties

| Property | Description |
| --- | --- |
| [destinationRenderTexture](TerrainTools.PaintContext-destinationRenderTexture.md) | (Read Only) RenderTexture that an edit operation writes to modify the data. |
| [heightWorldSpaceMin](TerrainTools.PaintContext-heightWorldSpaceMin.md) | The minimum height of all Terrain tiles that this PaintContext touches in world space. |
| [heightWorldSpaceSize](TerrainTools.PaintContext-heightWorldSpaceSize.md) | The height range (from Min to Max) of all Terrain tiles that this PaintContext touches in world space. |
| [oldRenderTexture](TerrainTools.PaintContext-oldRenderTexture.md) | (Read Only) The value of RenderTexture.active at the time CreateRenderTargets is called. |
| [originTerrain](TerrainTools.PaintContext-originTerrain.md) | (Read Only) The Terrain used to build the PaintContext. |
| [pixelRect](TerrainTools.PaintContext-pixelRect.md) | (Read Only) The pixel rectangle that this PaintContext represents. |
| [pixelSize](TerrainTools.PaintContext-pixelSize.md) | (Read Only) The size of a PaintContext pixel in terrain units (as defined by originTerrain.) |
| [sourceRenderTexture](TerrainTools.PaintContext-sourceRenderTexture.md) | (Read Only) Render target that stores the original data from the Terrain tiles. |
| [targetTextureHeight](TerrainTools.PaintContext-targetTextureHeight.md) | (Read Only) The height of the target terrain texture. This is the resolution for a single Terrain. |
| [targetTextureWidth](TerrainTools.PaintContext-targetTextureWidth.md) | (Read Only) The width of the target terrain texture. This is the resolution for a single Terrain. |
| [terrainCount](TerrainTools.PaintContext-terrainCount.md) | (Read Only) The number of Terrain tiles in this PaintContext. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PaintContext](TerrainTools.PaintContext-ctor.md) | Creates a new PaintContext, to edit a target texture on a Terrain, in a region defined by pixelRect. |

### Public Methods

| Method | Description |
| --- | --- |
| [Cleanup](TerrainTools.PaintContext.Cleanup.md) | Releases the allocated resources of this PaintContext. |
| [CreateRenderTargets](TerrainTools.PaintContext.CreateRenderTargets.md) | Creates the sourceRenderTexture and destinationRenderTexture. |
| [Gather](TerrainTools.PaintContext.Gather.md) | Gathers user-specified Texture data into sourceRenderTexture. |
| [GatherAlphamap](TerrainTools.PaintContext.GatherAlphamap.md) | Gathers the alphamap information into sourceRenderTexture. |
| [GatherHeightmap](TerrainTools.PaintContext.GatherHeightmap.md) | Gathers the heightmap information into sourceRenderTexture. |
| [GatherHoles](TerrainTools.PaintContext.GatherHoles.md) | Gathers the Terrain holes information into sourceRenderTexture. |
| [GatherNormals](TerrainTools.PaintContext.GatherNormals.md) | Gathers the normal information into sourceRenderTexture. |
| [GetClippedPixelRectInRenderTexturePixels](TerrainTools.PaintContext.GetClippedPixelRectInRenderTexturePixels.md) | Retrieves the clipped pixel rectangle for a Terrain, relative to the PaintContext render textures. |
| [GetClippedPixelRectInTerrainPixels](TerrainTools.PaintContext.GetClippedPixelRectInTerrainPixels.md) | Retrieves the clipped pixel rectangle for a Terrain. |
| [GetTerrain](TerrainTools.PaintContext.GetTerrain.md) | Retrieves a Terrain from the PaintContext. |
| [Scatter](TerrainTools.PaintContext.Scatter.md) | Applies an edited PaintContext by copying modifications back to user-specified RenderTextures for the source Terrain tiles. |
| [ScatterAlphamap](TerrainTools.PaintContext.ScatterAlphamap.md) | Applies an edited alphamap PaintContext by copying modifications back to the source Terrain tiles. |
| [ScatterHeightmap](TerrainTools.PaintContext.ScatterHeightmap.md) | Applies an edited heightmap PaintContext by copying modifications back to the source Terrain tiles. |
| [ScatterHoles](TerrainTools.PaintContext.ScatterHoles.md) | Applies an edited Terrain holes PaintContext by copying modifications back to the source Terrain tiles. |

### Static Methods

| Method | Description |
| --- | --- |
| [ApplyDelayedActions](TerrainTools.PaintContext.ApplyDelayedActions.md) | Flushes the delayed actions created by PaintContext heightmap and alphamap modifications. |
| [CreateFromBounds](TerrainTools.PaintContext.CreateFromBounds.md) | Constructs a PaintContext that you can use to edit a texture on a Terrain, in the region defined by boundsInTerrainSpace and extraBorderPixels. |
