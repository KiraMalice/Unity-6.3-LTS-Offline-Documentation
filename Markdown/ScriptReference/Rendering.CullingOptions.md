---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullingOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullingOptions.html"
source_sha256: f5314072a00c80efa9d1fd7642ad163d10b76935bb8fbafd0cfcef9ef769dfd6
---

# CullingOptions

enumeration

## Declaration

```csharp

```

### Description

Flags used by [ScriptableCullingParameters.cullingOptions](Rendering.ScriptableCullingParameters-cullingOptions.md) to configure a culling operation.

Unity sets some of the [CullingOptions](Rendering.CullingOptions.md) flags with default values, and others depending on the properties of the [Camera](Camera.md) from which you obtained the [ScriptableCullingParameters](Rendering.ScriptableCullingParameters.md) struct. You can override these values before performing the culling operation.  
  
Additional resources: [ScriptableCullingParameters.cullingOptions](Rendering.ScriptableCullingParameters-cullingOptions.md), [ScriptableRenderContext.Cull](Rendering.ScriptableRenderContext.Cull.md), [Camera](Camera.md).

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.CullingOptions.None.md) | Unset all CullingOptions flags. |
| [ForceEvenIfCameraIsNotActive](Rendering.CullingOptions.ForceEvenIfCameraIsNotActive.md) | When this flag is set, Unity performs the culling operation even if the Camera is not active. |
| [OcclusionCull](Rendering.CullingOptions.OcclusionCull.md) | When this flag is set, Unity performs occlusion culling as part of the culling operation. |
| [NeedsLighting](Rendering.CullingOptions.NeedsLighting.md) | When this flag is set, Unity culls Lights as part of the culling operation. |
| [NeedsReflectionProbes](Rendering.CullingOptions.NeedsReflectionProbes.md) | When this flag is set, Unity culls Reflection Probes as part of the culling operation. |
| [Stereo](Rendering.CullingOptions.Stereo.md) | When this flag is set, Unity culls both eyes together for stereo rendering. |
| [DisablePerObjectCulling](Rendering.CullingOptions.DisablePerObjectCulling.md) | When this flag is set, Unity does not perform per-object culling. |
| [ShadowCasters](Rendering.CullingOptions.ShadowCasters.md) | When this flag is set, Unity culls shadow casters as part of the culling operation. |
