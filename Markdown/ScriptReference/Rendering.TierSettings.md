---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.TierSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.TierSettings.html"
source_sha256: 0d9a23d70993a104c8c1e8f0d152f61627e9255777c070db1820328159bb40e6
---

# TierSettings

struct in
UnityEditor.Rendering

## Declaration

```csharp

```

### Description

A struct that represents graphics settings for a given build target and [graphics tier](../Manual/graphics-tiers.md).

**Note:** Graphics tiers and tier settings are only supported in the Built-in Render Pipeline.  
  
You can configure these settings in the Unity Editor, in the [Graphics Settings](../Manual/class-GraphicsSettings.md) window.  
  
Additional resources: [Graphics tiers](../Manual/graphics-tiers.md), [GraphicsTier](Rendering.GraphicsTier.md), [Graphics.activeTier](Graphics-activeTier.md), [EditorGraphicsSettings.GetTierSettings](Rendering.EditorGraphicsSettings.GetTierSettings.md), [EditorGraphicsSettings.SetTierSettings](Rendering.EditorGraphicsSettings.SetTierSettings.md).

### Properties

| Property | Description |
| --- | --- |
| [cascadedShadowMaps](Rendering.TierSettings-cascadedShadowMaps.md) | Whether to use cascaded shadow maps. |
| [detailNormalMap](Rendering.TierSettings-detailNormalMap.md) | Whether to sample a Detail Normal Map, if assigned. |
| [enableLPPV](Rendering.TierSettings-enableLPPV.md) | Whether Light Probe Proxy Volume should be used. |
| [hdr](Rendering.TierSettings-hdr.md) | Whether to enable High Dynamic Range (HDR) rendering. |
| [hdrMode](Rendering.TierSettings-hdrMode.md) | The format to use for the HDR buffer. |
| [prefer32BitShadowMaps](Rendering.TierSettings-prefer32BitShadowMaps.md) | Whether Unity should try to use 32-bit shadow maps, where possible. |
| [realtimeGICPUUsage](Rendering.TierSettings-realtimeGICPUUsage.md) | The RealtimeGICPUUsage to use. |
| [reflectionProbeBlending](Rendering.TierSettings-reflectionProbeBlending.md) | Whether to enable Reflection Probes Blending. |
| [reflectionProbeBoxProjection](Rendering.TierSettings-reflectionProbeBoxProjection.md) | Whether to use Reflection Probes Box Projection. |
| [renderingPath](Rendering.TierSettings-renderingPath.md) | The rendering path to use. |
| [semitransparentShadows](Rendering.TierSettings-semitransparentShadows.md) | Whether to enable Semitransparent Shadows. |
| [standardShaderQuality](Rendering.TierSettings-standardShaderQuality.md) | The Standard Shader Quality. |
