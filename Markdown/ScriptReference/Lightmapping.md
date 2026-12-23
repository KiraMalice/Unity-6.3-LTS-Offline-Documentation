---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.html"
source_sha256: 93c03935b58e9ac6bec1a2a3879d79510956ed763d03c337b06662945df804c4
---

# Lightmapping

class in
UnityEditor

## Declaration

```csharp

```

### Description

Allows to control the lightmapping job.

Before starting the job the bake settings can be set via [LightingSettings](LightingSettings.md).  
  
Additional resources: [LightingSettings](LightingSettings.md).

### Static Properties

| Property | Description |
| --- | --- |
| [bakedGI](Lightmapping-bakedGI.md) | This property is now obsolete. Use LightingSettings.bakedGI. |
| [bakeOnSceneLoad](Lightmapping-bakeOnSceneLoad.md) | Determines whether lighting data should be generated when loading a scene, for scenes that have not already been baked. |
| [buildProgress](Lightmapping-buildProgress.md) | Returns the current lightmapping build progress or 0 if Lightmapping.isRunning is false. |
| [isRunning](Lightmapping-isRunning.md) | Returns true when the bake job is running, false otherwise (Read Only). |
| [lightingDataAsset](Lightmapping-lightingDataAsset.md) | The lighting data asset used by the active Scene. |
| [lightingSettings](Lightmapping-lightingSettings.md) | The LightingSettings that will be used for the current Scene. Will throw an exception if it is null. |
| [lightingSettingsDefaults](Lightmapping-lightingSettingsDefaults.md) | Default LightingSettings that Unity uses for Scenes where lightingSettings is not assigned. (Read only) |
| [realtimeGI](Lightmapping-realtimeGI.md) | This property is now obsolete. Use LightingSettings.realtimeGI. |

### Static Methods

| Method | Description |
| --- | --- |
| [AddBakeDelegate](Lightmapping.AddBakeDelegate.md) | Set a delegate that bakes additional data. This delegate must set its done parameter to true once baking is finished to unlock the baking pipeline. |
| [Bake](Lightmapping.Bake.md) | Starts a synchronous bake job. |
| [BakeAsync](Lightmapping.BakeAsync.md) | Starts an asynchronous bake job. |
| [BakeMultipleScenes](Lightmapping.BakeMultipleScenes.md) | Bakes an array of Scenes. |
| [BakeReflectionProbe](Lightmapping.BakeReflectionProbe.md) | Starts a synchronous bake job for the probe. |
| [Cancel](Lightmapping.Cancel.md) | Cancels the currently running asynchronous bake job. |
| [Clear](Lightmapping.Clear.md) | Deletes all runtime data for the currently loaded Scenes. |
| [ClearDiskCache](Lightmapping.ClearDiskCache.md) | Clears the cache used by lightmaps, reflection probes and default reflection. |
| [ClearLightingDataAsset](Lightmapping.ClearLightingDataAsset.md) | For the currently loaded Scenes, this method deletes the Lighting Data Asset and any linked lightmaps and Reflection Probe assets. |
| [GetAdditionalBakeDelegate](Lightmapping.GetAdditionalBakeDelegate.md) | Get the currently set additional bake delegate. |
| [GetLightingDataAssetForScene](Lightmapping.GetLightingDataAssetForScene.md) | Gets the LightingDataAsset associated with a specific scene. This method will return null if the scene has no LightingDataAsset, or the scene is invalid. |
| [GetLightingSettingsForScene](Lightmapping.GetLightingSettingsForScene.md) | Gets the LightingSettings object of a Scene object. |
| [GetTerrainGIChunks](Lightmapping.GetTerrainGIChunks.md) | Get how many chunks the terrain is divided into for GI baking. |
| [HasDynamicGILightmapTextures](Lightmapping.HasDynamicGILightmapTextures.md) | Determines whether any of the currently loaded scenes have Enlighten Dynamic GI lightmaps. |
| [RemoveBakeDelegate](Lightmapping.RemoveBakeDelegate.md) | Remove a delegate that bakes additional data. |
| [ResetAdditionalBakeDelegate](Lightmapping.ResetAdditionalBakeDelegate.md) | Resets the additional bake delegate to Unity's default. |
| [SetAdditionalBakeDelegate](Lightmapping.SetAdditionalBakeDelegate.md) | Set a delegate that bakes additional data. This delegates must set its done parameter to true once baking is finished to unlock the baking pipeline. Must be reset by calling ResetDelegate again. |
| [SetLightingDataAssetForScene](Lightmapping.SetLightingDataAssetForScene.md) | Sets the LightingDataAsset associated with a specific scene. |
| [SetLightingSettingsForScene](Lightmapping.SetLightingSettingsForScene.md) | Applies the settings specified in the LightingSettings object to the Scene object. |
| [SetLightingSettingsForScenes](Lightmapping.SetLightingSettingsForScenes.md) | Applies the settings specified in the LightingSettings object to an array of Scene objects. |
| [Tetrahedralize](Lightmapping.Tetrahedralize.md) | Calculates tetrahderons from positions using Delaunay Tetrahedralization. |
| [TryGetLightingSettings](Lightmapping.TryGetLightingSettings.md) | Fetches the Lighting Settings for the current Scene. Will return false if it is null. |

### Events

| Event | Description |
| --- | --- |
| [bakeCancelled](Lightmapping-bakeCancelled.md) | Event which is called when bake job is cancelled. |
| [bakeCompleted](Lightmapping-bakeCompleted.md) | Event which is called when bake job is completed. Only called when LightingSettings.autoGenerate is set to false. |
| [bakeStarted](Lightmapping-bakeStarted.md) | Event which is called when a bake is started. Only called when LightingSettings.autoGenerate is set to false. |
| [inputExtraction](Lightmapping-inputExtraction.md) | Event which is called when the bake job calls InputExtraction.ExtractFromScene. This happens when a bake is started from the Editor or a bake is started with the lightmapping API. Additional resources: Lightmapping.Bake, Lightmapping.BakeAsync. |
| [lightingDataAssetCleared](Lightmapping-lightingDataAssetCleared.md) | Event which is called when a LightingData asset is removed from the project. |
| [lightingDataCleared](Lightmapping-lightingDataCleared.md) | Event which is called when baked Global Illumination data is cleared from the scene and from renderers. |
| [lightingDataUpdated](Lightmapping-lightingDataUpdated.md) | Event which is called when any lighting data is updated as part of the GI backing process. |
| [started](Lightmapping-started.md) | Delegate which is called when bake job is started. |

### Delegates

| Delegate | Description |
| --- | --- |
| [AdditionalBakeDelegate](Lightmapping.AdditionalBakeDelegate.md) | Delegate called at the last stage of the baking pipeline. |
| [BakeDelegate](Lightmapping.BakeDelegate.md) | Delegate called at the last stage of the baking pipeline. |
| [InputExtractionFunction](Lightmapping.InputExtractionFunction.md) | Delegate used by Lightmapping.InputExtraction callback. This can be used to modify the BakeInput in order to customize baking. |
| [OnCompletedFunction](Lightmapping.OnCompletedFunction.md) | Delegate used by Lightmapping.completed callback. |
| [OnStartedFunction](Lightmapping.OnStartedFunction.md) | Delegate used by Lightmapping.started callback. |
