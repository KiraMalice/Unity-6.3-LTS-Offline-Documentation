---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SupportedRenderingFeatures.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SupportedRenderingFeatures.html"
source_sha256: d88d8eace6a4257e511b9d03e0e5d9418191a173d98f9140247e6517b58acaf0
---

# SupportedRenderingFeatures

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Describes the rendering features supported by a given render pipeline.

Set the active supported rendering features when enabling a render pipeline. This will change the state of the editor UI to reflect the changes.

### Static Properties

| Property | Description |
| --- | --- |
| [active](Rendering.SupportedRenderingFeatures-active.md) | Get / Set a SupportedRenderingFeatures. |

### Properties

| Property | Description |
| --- | --- |
| [ambientProbeBaking](Rendering.SupportedRenderingFeatures-ambientProbeBaking.md) | Determines if this renderer supports ambient probe baking. |
| [defaultMixedLightingModes](Rendering.SupportedRenderingFeatures-defaultMixedLightingModes.md) | This is the fallback mode if the mode the user had previously selected is no longer available. See SupportedRenderingFeatures.mixedLightingModes. |
| [defaultReflectionProbeBaking](Rendering.SupportedRenderingFeatures-defaultReflectionProbeBaking.md) | Specifies whether this renderer bakes a default Reflection Probe. |
| [editableMaterialRenderQueue](Rendering.SupportedRenderingFeatures-editableMaterialRenderQueue.md) | Determines whether the Scriptable Render Pipeline will override the default Material’s Render Queue settings and, if true, hides the Render Queue property in the Inspector. |
| [enlighten](Rendering.SupportedRenderingFeatures-enlighten.md) | Determines if Enlighten Realtime Global Illumination lightmapper is supported by the currently selected pipeline. If it is not supported, Enlighten-specific settings do not appear in the Editor, which then defaults to the CPU Lightmapper. |
| [lightmapBakeTypes](Rendering.SupportedRenderingFeatures-lightmapBakeTypes.md) | What baking types are supported. The unsupported ones will be hidden from the UI. See LightmapBakeType. |
| [lightmapsModes](Rendering.SupportedRenderingFeatures-lightmapsModes.md) | Specifies what modes are supported. Has to be at least one. See LightmapsMode. |
| [lightProbeProxyVolumes](Rendering.SupportedRenderingFeatures-lightProbeProxyVolumes.md) | Are light probe proxy volumes supported? |
| [mixedLightingModes](Rendering.SupportedRenderingFeatures-mixedLightingModes.md) | Specifies what LightmapMixedBakeModes that are supported. Please define a SupportedRenderingFeatures.defaultMixedLightingModes in case multiple modes are supported. |
| [motionVectors](Rendering.SupportedRenderingFeatures-motionVectors.md) | Are motion vectors supported? |
| [overridesEnableLODCrossFade](Rendering.SupportedRenderingFeatures-overridesEnableLODCrossFade.md) | Specifies whether the renderer overrides the Enable LOD Cross Fade settings in the Quality Settings Panel. If It does, the renderer does not need the built-in UI for Enable LOD Cross Fade settings. |
| [overridesEnvironmentLighting](Rendering.SupportedRenderingFeatures-overridesEnvironmentLighting.md) | Determines if the renderer will override the Environment Lighting and will no longer need the built-in UI for it. |
| [overridesFog](Rendering.SupportedRenderingFeatures-overridesFog.md) | Determines if the renderer will override the fog settings in the Lighting Panel and will no longer need the built-in UI for it. |
| [overridesLightProbeSystem](Rendering.SupportedRenderingFeatures-overridesLightProbeSystem.md) | Determines if the renderer will override the light probe system with a different one. |
| [overridesLightProbeSystemWarningMessage](Rendering.SupportedRenderingFeatures-overridesLightProbeSystemWarningMessage.md) | The message to display in the LightProbeGroup editor if the light probe system is overridden by the renderer. |
| [overridesLODBias](Rendering.SupportedRenderingFeatures-overridesLODBias.md) | Specifies whether the renderer overrides the LOD bias settings in the Quality Settings Panel. If It does, the renderer does not need the built-in UI for LOD bias settings. |
| [overridesMaximumLODLevel](Rendering.SupportedRenderingFeatures-overridesMaximumLODLevel.md) | Specifies whether the renderer overrides the maximum LOD level settings in the Quality Settings Panel. If It does, the renderer does not need the built-in UI for maximum LOD level settings. |
| [overridesOtherLightingSettings](Rendering.SupportedRenderingFeatures-overridesOtherLightingSettings.md) | Determines if the renderer will override halo and flare settings in the Lighting Panel and will no longer need the built-in UI for it. |
| [overridesRealtimeReflectionProbes](Rendering.SupportedRenderingFeatures-overridesRealtimeReflectionProbes.md) | Specifies whether the render pipeline overrides the real-time Reflection Probes settings in the Quality settings. If It does, the render pipeline does not need the built-in UI for real-time Reflection Probes settings. |
| [overridesShadowmask](Rendering.SupportedRenderingFeatures-overridesShadowmask.md) | Specifies whether the render pipeline overrides the Shadowmask settings in the Quality settings. |
| [particleSystemInstancing](Rendering.SupportedRenderingFeatures-particleSystemInstancing.md) | Determines if the renderer supports Particle System GPU instancing. |
| [receiveShadows](Rendering.SupportedRenderingFeatures-receiveShadows.md) | Can renderers support receiving shadows? |
| [reflectionProbeModes](Rendering.SupportedRenderingFeatures-reflectionProbeModes.md) | Flags for supported reflection probes. |
| [reflectionProbes](Rendering.SupportedRenderingFeatures-reflectionProbes.md) | Are reflection probes supported? |
| [reflectionProbesBlendDistance](Rendering.SupportedRenderingFeatures-reflectionProbesBlendDistance.md) | If this property is true, the blend distance field in the Reflection Probe Inspector window is editable. |
| [rendererPriority](Rendering.SupportedRenderingFeatures-rendererPriority.md) | Determines if the renderer supports renderer priority sorting. |
| [rendererProbes](Rendering.SupportedRenderingFeatures-rendererProbes.md) | Determines whether the Renderer supports probe lighting. |
| [rendersUIOverlay](Rendering.SupportedRenderingFeatures-rendersUIOverlay.md) | Determines whether the function to render UI overlays is called by SRP and not by the engine. |
| [skyOcclusion](Rendering.SupportedRenderingFeatures-skyOcclusion.md) | If True, the renderer supports sky occlusion in Probe Volumes. |
| [supportsClouds](Rendering.SupportedRenderingFeatures-supportsClouds.md) | If True, the renderer supports cloud layers or volumetric clouds. |
| [supportsHDR](Rendering.SupportedRenderingFeatures-supportsHDR.md) | If True, the renderer supports HDR display output. |
