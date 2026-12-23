---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.html"
source_sha256: 0e74a0f04afba89a3ddcdd12af58818e93dbdb28a4b783bda6250648425e7a85
---

# TerrainPaintUtility

class in
UnityEngine.TerrainTools

/

Implemented in:[UnityEngine.TerrainModule](UnityEngine.TerrainModule.md)

## Declaration

```csharp

```

### Description

A set of utility functions for custom terrain paint tools.

### Static Methods

| Method | Description |
| --- | --- |
| [BeginPaintHeightmap](TerrainTools.TerrainPaintUtility.BeginPaintHeightmap.md) | Helper function to set up a PaintContext for modifying the heightmap of one or more Terrain tiles. |
| [BeginPaintHoles](TerrainTools.TerrainPaintUtility.BeginPaintHoles.md) | Helper function to set up a PaintContext for modifying the Terrain holes of one or more Terrain tiles. |
| [BeginPaintTexture](TerrainTools.TerrainPaintUtility.BeginPaintTexture.md) | Helper function to set up a PaintContext for modifying the alphamap of one or more Terrain tiles. |
| [BuildTransformPaintContextUVToPaintContextUV](TerrainTools.TerrainPaintUtility.BuildTransformPaintContextUVToPaintContextUV.md) | Builds a Scale & Offset transform to convert between one PaintContext's UV space and another PaintContext's UV space. |
| [CalculateBrushTransform](TerrainTools.TerrainPaintUtility.CalculateBrushTransform.md) | Creates a BrushTransform from the input parameters. |
| [CollectNormals](TerrainTools.TerrainPaintUtility.CollectNormals.md) | Helper function to set up a PaintContext that collects mesh normal data from one or more Terrain tiles. |
| [EndPaintHeightmap](TerrainTools.TerrainPaintUtility.EndPaintHeightmap.md) | Helper function to complete a heightmap modification. |
| [EndPaintHoles](TerrainTools.TerrainPaintUtility.EndPaintHoles.md) | Helper function to complete a Terrain holes modification. |
| [EndPaintTexture](TerrainTools.TerrainPaintUtility.EndPaintTexture.md) | Helper function to complete a texture alphamap modification. |
| [FindTerrainLayerIndex](TerrainTools.TerrainPaintUtility.FindTerrainLayerIndex.md) | Finds the index of a TerrainLayer in a Terrain tile. |
| [GetBlitMaterial](TerrainTools.TerrainPaintUtility.GetBlitMaterial.md) | Returns the default material for blitting operations. |
| [GetBrushWorldSizeLimits](TerrainTools.TerrainPaintUtility.GetBrushWorldSizeLimits.md) | Calculates the minimum and maximum Brush size limits, in world space. |
| [GetBuiltinPaintMaterial](TerrainTools.TerrainPaintUtility.GetBuiltinPaintMaterial.md) | Returns the built-in in paint material used by the built-in tools. |
| [GetCopyTerrainLayerMaterial](TerrainTools.TerrainPaintUtility.GetCopyTerrainLayerMaterial.md) | Returns the default copy terrain layer material. |
| [GetHeightBlitMaterial](TerrainTools.TerrainPaintUtility.GetHeightBlitMaterial.md) | Returns the Material to use when copying the Terrain heightmap. |
| [GetTerrainAlphaMapChecked](TerrainTools.TerrainPaintUtility.GetTerrainAlphaMapChecked.md) | Returns the alphamap texture at mapIndex. |
| [ReleaseContextResources](TerrainTools.TerrainPaintUtility.ReleaseContextResources.md) | Releases the allocated resources of the specified PaintContext. |
| [SetupTerrainToolMaterialProperties](TerrainTools.TerrainPaintUtility.SetupTerrainToolMaterialProperties.md) | Sets up all of the material properties used by functions in TerrainTool.cginc. |
