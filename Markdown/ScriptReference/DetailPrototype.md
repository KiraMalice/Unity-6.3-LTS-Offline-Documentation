---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DetailPrototype.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DetailPrototype.html"
source_sha256: b097adcd824832232471f5c1e77a63f162d13aae5e07548da60ffc707c70e241
---

# DetailPrototype

class in
UnityEngine

/

Implemented in:[UnityEngine.TerrainModule](UnityEngine.TerrainModule.md)

## Declaration

```csharp

```

### Description

Detail prototype used by the Terrain GameObject.

### Properties

| Property | Description |
| --- | --- |
| [alignToGround](DetailPrototype-alignToGround.md) | Rotate detail axis parallel to the ground's normal direction, so that the detail is perpendicular to the ground. |
| [density](DetailPrototype-density.md) | Controls detail density for this detail prototype, relative to it's size. |
| [dryColor](DetailPrototype-dryColor.md) | Color when the DetailPrototypes are "dry". |
| [healthyColor](DetailPrototype-healthyColor.md) | Color when the DetailPrototypes are "healthy". |
| [holeEdgePadding](DetailPrototype-holeEdgePadding.md) | Controls how far away detail objects are from the edge of the hole area. |
| [maxHeight](DetailPrototype-maxHeight.md) | Maximum height of the grass billboards (if render mode is GrassBillboard). |
| [maxWidth](DetailPrototype-maxWidth.md) | Maximum width of the grass billboards (if render mode is GrassBillboard). |
| [minHeight](DetailPrototype-minHeight.md) | Minimum height of the grass billboards (if render mode is GrassBillboard). |
| [minWidth](DetailPrototype-minWidth.md) | Minimum width of the grass billboards (if render mode is GrassBillboard). |
| [noiseSeed](DetailPrototype-noiseSeed.md) | Specifies the random seed value for detail object placement. |
| [noiseSpread](DetailPrototype-noiseSpread.md) | Controls the spatial frequency of the noise pattern used to vary the scale and color of the detail objects. |
| [positionJitter](DetailPrototype-positionJitter.md) | Controls how Unity generates the detail positions. |
| [prototype](DetailPrototype-prototype.md) | GameObject used by the DetailPrototype. |
| [prototypeTexture](DetailPrototype-prototypeTexture.md) | Texture used by the DetailPrototype. |
| [renderMode](DetailPrototype-renderMode.md) | Render mode for the DetailPrototype. |
| [targetCoverage](DetailPrototype-targetCoverage.md) | Controls the detail's target coverage. |
| [useDensityScaling](DetailPrototype-useDensityScaling.md) | Indicates the global density scale set in the terrain settings affects this detail prototype. |
| [useInstancing](DetailPrototype-useInstancing.md) | Indicates whether this detail prototype uses GPU Instancing for rendering. |
| [usePrototypeMesh](DetailPrototype-usePrototypeMesh.md) | Indicates whether this detail prototype uses the Mesh object from the GameObject specified by prototype. |

### Public Methods

| Method | Description |
| --- | --- |
| [Validate](DetailPrototype.Validate.md) | Returns true if the detail prototype is valid and the Terrain can accept it. |
