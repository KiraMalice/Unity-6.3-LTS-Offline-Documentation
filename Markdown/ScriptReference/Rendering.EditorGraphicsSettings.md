---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorGraphicsSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorGraphicsSettings.html"
source_sha256: b17e467b6c8816ec96d856fa9e43fcbc4fd4d3ec38a8bf73b0e5607894bb989a
---

# EditorGraphicsSettings

class in
UnityEditor.Rendering

## Declaration

```csharp

```

### Description

Editor-specific script interface for [Graphics Settings](../Manual/class-GraphicsSettings.md).

### Static Properties

| Property | Description |
| --- | --- |
| [albedoSwatches](Rendering.EditorGraphicsSettings-albedoSwatches.md) | Returns an array of AlbedoSwatchInfo. |
| [batchRendererGroupShaderStrippingMode](Rendering.EditorGraphicsSettings-batchRendererGroupShaderStrippingMode.md) | The current mode the BatchRendererGroup stripping is set to. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetRenderPipelineGlobalSettingsAsset](Rendering.EditorGraphicsSettings.GetRenderPipelineGlobalSettingsAsset.md) | Gets the RenderPipelineGlobalSettings asset registered for the given RenderPipeline asset. |
| [GetRenderPipelineSettingsFromInterface](Rendering.EditorGraphicsSettings.GetRenderPipelineSettingsFromInterface.md) | Get all settings for the currently active pipeline that implement TSettingsInterfaceType . |
| [GetShaderBuildSettings](Rendering.EditorGraphicsSettings.GetShaderBuildSettings.md) | Gets the currently active set of shader build settings. |
| [GetSupportedRenderPipelineGraphicsSettingsTypesForPipeline](Rendering.EditorGraphicsSettings.GetSupportedRenderPipelineGraphicsSettingsTypesForPipeline.md) | Retrieves the IRenderPipelineGraphicsSettings available for the given RenderPipelineAsset. |
| [GetTierSettings](Rendering.EditorGraphicsSettings.GetTierSettings.md) | Returns TierSettings for a given build target and graphics tier. |
| [PopulateRenderPipelineGraphicsSettings](Rendering.EditorGraphicsSettings.PopulateRenderPipelineGraphicsSettings.md) | Fills the settingsList with all the available IRenderPipelineGraphicsSettings that are supported for the RenderPipelineGlobalSettings asset. |
| [SetRenderPipelineGlobalSettingsAsset](Rendering.EditorGraphicsSettings.SetRenderPipelineGlobalSettingsAsset.md) | The method sets the association between the given RenderPipeline asset and the RenderPipelineGlobalSettings asset. |
| [SetShaderBuildSettings](Rendering.EditorGraphicsSettings.SetShaderBuildSettings.md) | Sets the currently active shader build settings. |
| [SetTierSettings](Rendering.EditorGraphicsSettings.SetTierSettings.md) | Set the TierSettings for a given build target and graphics tier. |
| [TryGetFirstRenderPipelineSettingsFromInterface](Rendering.EditorGraphicsSettings.TryGetFirstRenderPipelineSettingsFromInterface.md) | Get the first settings for the currently active pipeline that implements TSettingsInterfaceType . |
| [TryGetRenderPipelineSettingsForPipeline](Rendering.EditorGraphicsSettings.TryGetRenderPipelineSettingsForPipeline.md) | Retrieves the settings object of type TSettings for the pipeline of type TPipeline if it is registered. |
| [TryGetRenderPipelineSettingsFromInterface](Rendering.EditorGraphicsSettings.TryGetRenderPipelineSettingsFromInterface.md) | Retrieves the array of the settings objects of type TSettingsInterfaceType for the active Render Pipeline if they are registered. |
| [TryGetRenderPipelineSettingsFromInterfaceForPipeline](Rendering.EditorGraphicsSettings.TryGetRenderPipelineSettingsFromInterfaceForPipeline.md) | Retrieves the array of the settings objects of type TSettingsInterfaceType for the pipeline of type TPipeline if they are registered. |
