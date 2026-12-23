---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.html"
source_sha256: 68e408f964ba04d9b69c0424f06cab3c1587121954bb064e0fe2daee92e558bb
---

# QualitySettings

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp

```

### Description

This represents the script interface for [Quality Settings](../Manual/class-QualitySettings.md).

Use the `QualitySettings` class to change the current quality level at runtime. You can check the details of quality settings in your project's [Quality Settings](../Manual/class-QualitySettings.md).

### Static Properties

| Property | Description |
| --- | --- |
| [activeColorSpace](QualitySettings-activeColorSpace.md) | Active color space (Read Only). |
| [anisotropicFiltering](QualitySettings-anisotropicFiltering.md) | Global anisotropic filtering mode. |
| [antiAliasing](QualitySettings-antiAliasing.md) | Choose the level of Multi-Sample Anti-aliasing (MSAA) that the GPU performs. |
| [asyncUploadBufferSize](QualitySettings-asyncUploadBufferSize.md) | Sets the ring buffer size used for asynchronous texture and mesh data uploads. |
| [asyncUploadPersistentBuffer](QualitySettings-asyncUploadPersistentBuffer.md) | This flag determines whether Unity retains the ring buffer allocation used for asynchronous texture and mesh uploads after all upload operations have completed. |
| [asyncUploadTimeSlice](QualitySettings-asyncUploadTimeSlice.md) | Sets the time-slice allocated per frame for asynchronous texture and mesh data uploads. |
| [billboardsFaceCameraPosition](QualitySettings-billboardsFaceCameraPosition.md) | If enabled, billboards will face towards camera position rather than camera orientation. |
| [count](QualitySettings-count.md) | The number of Quality Levels. |
| [desiredColorSpace](QualitySettings-desiredColorSpace.md) | Desired color space (Read Only). |
| [enableLODCrossFade](QualitySettings-enableLODCrossFade.md) | Enables or disables LOD Cross Fade. |
| [globalTextureMipmapLimit](QualitySettings-globalTextureMipmapLimit.md) | Indicates how many of the highest-resolution mips of each texture Unity does not upload at the given quality level. To set more specific mipmap limits, you can flag textures to ignore mipmap limits or assign them to mipmap limit groups. |
| [lodBias](QualitySettings-lodBias.md) | The multiplier that scales the LOD transition thresholds for all LOD Groups. |
| [maximumLODLevel](QualitySettings-maximumLODLevel.md) | A maximum LOD level. All LOD groups. |
| [maxQueuedFrames](QualitySettings-maxQueuedFrames.md) | Maximum number of frames queued up by graphics driver. |
| [meshLodThreshold](QualitySettings-meshLodThreshold.md) | Global error threshold that Unity uses when selecting a Mesh LOD level. A higher value results in faster transitions to less detailed Mesh LODs. |
| [names](QualitySettings-names.md) | The indexed list of available Quality Settings. |
| [particleRaycastBudget](QualitySettings-particleRaycastBudget.md) | Budget for how many ray casts can be performed per frame for approximate collision testing. |
| [pixelLightCount](QualitySettings-pixelLightCount.md) | The maximum number of pixel lights that should affect any object. |
| [realtimeGICPUUsage](QualitySettings-realtimeGICPUUsage.md) | How much CPU usage to assign to the final lighting calculations at runtime. |
| [realtimeReflectionProbes](QualitySettings-realtimeReflectionProbes.md) | Enables or disables real-time reflection probes. |
| [renderPipeline](QualitySettings-renderPipeline.md) | The RenderPipelineAsset that defines the override render pipeline for the current quality level. |
| [resolutionScalingFixedDPIFactor](QualitySettings-resolutionScalingFixedDPIFactor.md) | In resolution scaling mode, this factor is used to multiply with the target Fixed DPI specified to get the actual Fixed DPI to use for this quality setting. |
| [shadowCascade2Split](QualitySettings-shadowCascade2Split.md) | The normalized cascade distribution for a 2 cascade setup. The value defines the position of the cascade with respect to Zero. |
| [shadowCascade4Split](QualitySettings-shadowCascade4Split.md) | The normalized cascade start position for a 4 cascade setup. Each member of the vector defines the normalized position of the coresponding cascade with respect to Zero. |
| [shadowCascades](QualitySettings-shadowCascades.md) | Number of cascades to use for directional light shadows. |
| [shadowDistance](QualitySettings-shadowDistance.md) | Shadow drawing distance. |
| [shadowmaskMode](QualitySettings-shadowmaskMode.md) | The rendering mode of Shadowmask. |
| [shadowNearPlaneOffset](QualitySettings-shadowNearPlaneOffset.md) | Offset shadow frustum near plane. |
| [shadowProjection](QualitySettings-shadowProjection.md) | Directional light shadow projection. |
| [shadowResolution](QualitySettings-shadowResolution.md) | The default resolution of the shadow maps. |
| [shadows](QualitySettings-shadows.md) | Real-time Shadows type to be used. |
| [skinWeights](QualitySettings-skinWeights.md) | The maximum number of bones per vertex that are taken into account during skinning, for all meshes in the project. |
| [softParticles](QualitySettings-softParticles.md) | Should soft blending be used for particles? |
| [softVegetation](QualitySettings-softVegetation.md) | Use a two-pass shader for the vegetation in the terrain engine. |
| [streamingMipmapsActive](QualitySettings-streamingMipmapsActive.md) | Enable automatic streaming of texture mipmap levels based on their distance from all active cameras. |
| [streamingMipmapsAddAllCameras](QualitySettings-streamingMipmapsAddAllCameras.md) | Process all enabled Cameras for texture streaming (rather than just those with StreamingController components). |
| [streamingMipmapsMaxFileIORequests](QualitySettings-streamingMipmapsMaxFileIORequests.md) | The maximum number of active texture file IO requests from the texture streaming system. |
| [streamingMipmapsMaxLevelReduction](QualitySettings-streamingMipmapsMaxLevelReduction.md) | The maximum number of mipmap levels to discard for each texture. |
| [streamingMipmapsMemoryBudget](QualitySettings-streamingMipmapsMemoryBudget.md) | The total amount of memory (in megabytes, or in bytes, depending on your platform) to be used by streaming and non-streaming textures. |
| [streamingMipmapsRenderersPerFrame](QualitySettings-streamingMipmapsRenderersPerFrame.md) | The number of renderer instances that are processed each frame when calculating which texture mipmap levels should be streamed. |
| [terrainBasemapDistance](QualitySettings-terrainBasemapDistance.md) | Value set to Terrain.basemapDistance if TerrainQualityOverrides.BasemapDistance is set in terrainQualityOverrides. |
| [terrainBillboardStart](QualitySettings-terrainBillboardStart.md) | Value set to Terrain.treeBillboardDistance if TerrainQualityOverrides.BillboardStart is set in terrainQualityOverrides. |
| [terrainDetailDensityScale](QualitySettings-terrainDetailDensityScale.md) | Value set to Terrain.detailObjectDensity if TerrainQualityOverrides.DetailDensity is set in terrainQualityOverrides. |
| [terrainDetailDistance](QualitySettings-terrainDetailDistance.md) | Value set to Terrain.detailObjectDistance if TerrainQualityOverrides.DetailDistance is set in terrainQualityOverrides. |
| [terrainFadeLength](QualitySettings-terrainFadeLength.md) | Value set to Terrain.treeCrossFadeLength if TerrainQualityOverrides.FadeLength is set in terrainQualityOverrides. |
| [terrainMaxTrees](QualitySettings-terrainMaxTrees.md) | Value set to Terrain.treeMaximumFullLODCount if TerrainQualityOverrides.MaxTrees is set in terrainQualityOverrides. |
| [terrainPixelError](QualitySettings-terrainPixelError.md) | Value set to Terrain.heightmapPixelError if TerrainQualityOverrides.PixelError is set in terrainQualityOverrides. |
| [terrainQualityOverrides](QualitySettings-terrainQualityOverrides.md) | Controls which fields should have their values overriden in active Terrains. |
| [terrainTreeDistance](QualitySettings-terrainTreeDistance.md) | Value set to Terrain.treeDistance if TerrainQualityOverrides.TreeDistance is set in terrainQualityOverrides. |
| [useLegacyDetailDistribution](QualitySettings-useLegacyDetailDistribution.md) | Use the legacy pre-2022.2 algorithm for distributing details on terrain. |
| [vSyncCount](QualitySettings-vSyncCount.md) | Represents the number of vertical syncs that should pass between each frame. |

### Static Methods

| Method | Description |
| --- | --- |
| [DecreaseLevel](QualitySettings.DecreaseLevel.md) | Decrease the current quality level. |
| [ForEach](QualitySettings.ForEach.md) | Executes the given Action for each Quality Level configured in QualitySettings. |
| [GetActiveQualityLevelsForPlatform](QualitySettings.GetActiveQualityLevelsForPlatform.md) | [Editor Only] Obtains an array with the Quality Level indexes that are selected for the given platform. |
| [GetActiveQualityLevelsForPlatformCount](QualitySettings.GetActiveQualityLevelsForPlatformCount.md) | [Editor Only] Obtains the number of Quality Levels that are selected for a given platform. |
| [GetAllRenderPipelineAssetsForPlatform](QualitySettings.GetAllRenderPipelineAssetsForPlatform.md) | [Editor Only] Fills the given list with all the Render Pipeline Assets on any Quality Level for the given platform. Without filtering by Render Pipeline Asset type or null. |
| [GetQualityLevel](QualitySettings.GetQualityLevel.md) | Returns the current graphics quality level. |
| [GetQualitySettings](QualitySettings.GetQualitySettings.md) | Provides a reference to the QualitySettings object. |
| [GetRenderPipelineAssetAt](QualitySettings.GetRenderPipelineAssetAt.md) | Provides a reference to the RenderPipelineAsset that defines the override render pipeline for a given quality level. |
| [GetRenderPipelineAssetsForPlatform](QualitySettings.GetRenderPipelineAssetsForPlatform.md) | [Editor Only] Obtains a set with the non null Render Pipeline Assets selected on all the Quality Levels for the given platform. |
| [GetTextureMipmapLimitSettings](QualitySettings.GetTextureMipmapLimitSettings.md) | Retrieves a copy of the TextureMipmapLimitSettings from a texture mipmap limit group. |
| [IncreaseLevel](QualitySettings.IncreaseLevel.md) | Increase the current quality level. |
| [IsPlatformIncluded](QualitySettings.IsPlatformIncluded.md) | [Editor Only] Returns if the given platform is included by the Quality Level. |
| [SetLODSettings](QualitySettings.SetLODSettings.md) | Sets the lodBias and maximumLODLevel at the same time. |
| [SetQualityLevel](QualitySettings.SetQualityLevel.md) | Sets a new graphics quality level. |
| [SetTextureMipmapLimitSettings](QualitySettings.SetTextureMipmapLimitSettings.md) | Applies new TextureMipmapLimitSettings to the indicated texture mipmap limit group. |
| [TryExcludePlatformAt](QualitySettings.TryExcludePlatformAt.md) | [Editor Only] Excludes a platform for the given Quality Level. |
| [TryIncludePlatformAt](QualitySettings.TryIncludePlatformAt.md) | [Editor Only] Includes a platform to be supported by the Quality Level. |

### Events

| Event | Description |
| --- | --- |
| [activeQualityLevelChanged](QualitySettings-activeQualityLevelChanged.md) | Delegate that you can use to invoke custom code when Unity changes the current Quality Level. |
| [activeQualityLevelRenamed](QualitySettings-activeQualityLevelRenamed.md) | This can be used to invoke custom code when the currently active QualityLevel is being renamed. |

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
