---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceRenderSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceRenderSettings.html"
source_sha256: 0019064624e053be91fa28da67da8a82378dd9b6b31622d51e85dcb57dc2ad07
---

# AdaptivePerformanceRenderSettings

class in
UnityEngine.AdaptivePerformance

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

This class is used to store changes to a number of rendering quality settings that are applied when using
the Universal Render Pipeline.

### Static Properties

| Property | Description |
| --- | --- |
| [AntiAliasingQualityBias](AdaptivePerformance.AdaptivePerformanceRenderSettings.AntiAliasingQualityBias.md) | Adjust the quality of MSAA. |
| [DecalsDrawDistance](AdaptivePerformance.AdaptivePerformanceRenderSettings.DecalsDrawDistance.md) | Adjust the drawdistance for decals. |
| [LutBias](AdaptivePerformance.AdaptivePerformanceRenderSettings.LutBias.md) | Adjust the size of lookup tables that are used for color grading. |
| [MainLightShadowCascadesCountBias](AdaptivePerformance.AdaptivePerformanceRenderSettings.MainLightShadowCascadesCountBias.md) | Adjust the number of shadow cascades for the main camera in the scene. |
| [MainLightShadowmapResolutionMultiplier](AdaptivePerformance.AdaptivePerformanceRenderSettings.MainLightShadowmapResolutionMultiplier.md) | Amount to multiply the main lights shadowmap resolution. Values are clamped between 0 and 1. |
| [MaxShadowDistanceMultiplier](AdaptivePerformance.AdaptivePerformanceRenderSettings.MaxShadowDistanceMultiplier.md) | Adjust how far in the distance shadows will be rendered. Values are clamped between 0 and 1. |
| [RenderScaleMultiplier](AdaptivePerformance.AdaptivePerformanceRenderSettings.RenderScaleMultiplier.md) | Lower the resolution of the main camera to reduce fillrate and GPU load. |
| [ShadowQualityBias](AdaptivePerformance.AdaptivePerformanceRenderSettings.ShadowQualityBias.md) | Adjust the quality setting of shadows. |
| [SkipDynamicBatching](AdaptivePerformance.AdaptivePerformanceRenderSettings.SkipDynamicBatching.md) | Whether dynamic batching should be used when rendering multiple objects that share the same material. Useful on hardware that does not support instancing. |
| [SkipFrontToBackSorting](AdaptivePerformance.AdaptivePerformanceRenderSettings.SkipFrontToBackSorting.md) | Whether depth-based sorting should be enabled. When enabled, there is a higher load on the CPU but less rendering overdraw. When disabled, there is less CPU pressure but more overdraw. |
| [SkipTransparentObjects](AdaptivePerformance.AdaptivePerformanceRenderSettings.SkipTransparentObjects.md) | Whether transparent objects should be rendered When enabled, there is less rendering overdraw, but entire objects can disappear. |
