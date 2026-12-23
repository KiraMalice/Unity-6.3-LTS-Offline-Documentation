---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.PerObjectData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.PerObjectData.html"
source_sha256: ea12dea160a7b86562a9cf613b519776d5ec7c8d44a712c3e08b84fcff916e15
---

# PerObjectData

enumeration

## Declaration

```csharp

```

### Description

What kind of per-object data to setup during rendering.

At minimum, object transformation matrices are set up per-object, but extra data (e.g. lightmaps, light probes etc.) can be set up by combining PerObjectData flags.  
  
Additional resources: [DrawingSettings](Rendering.DrawingSettings.md), ScriptableRenderContext.DrawRenderers.

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.PerObjectData.None.md) | Do not setup any particular per-object data besides the transformation matrix. |
| [LightProbe](Rendering.PerObjectData.LightProbe.md) | Setup per-object light probe SH data. |
| [ReflectionProbes](Rendering.PerObjectData.ReflectionProbes.md) | Setup per-object reflection probe data. |
| [LightProbeProxyVolume](Rendering.PerObjectData.LightProbeProxyVolume.md) | Setup per-object light probe proxy volume data. |
| [Lightmaps](Rendering.PerObjectData.Lightmaps.md) | Setup per-object lightmaps. |
| [LightData](Rendering.PerObjectData.LightData.md) | Setup per-object light data. |
| [MotionVectors](Rendering.PerObjectData.MotionVectors.md) | Setup per-object motion vectors. |
| [LightIndices](Rendering.PerObjectData.LightIndices.md) | Setup per-object light indices. |
| [ReflectionProbeData](Rendering.PerObjectData.ReflectionProbeData.md) | Setup per-object reflection probe index offset and count. |
| [OcclusionProbe](Rendering.PerObjectData.OcclusionProbe.md) | Setup per-object occlusion probe data. |
| [OcclusionProbeProxyVolume](Rendering.PerObjectData.OcclusionProbeProxyVolume.md) | Setup per-object occlusion probe proxy volume data (occlusion in alpha channels). |
| [ShadowMask](Rendering.PerObjectData.ShadowMask.md) | Setup per-object shadowmask. |
