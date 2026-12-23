---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.TryGetCullingParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.TryGetCullingParameters.html"
source_sha256: 299c3fba83514bc1d82406a2f5678a160c2b57046f90d10aeadf3e423f07a60c
---

# [Camera](Camera.md).TryGetCullingParameters

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public bool TryGetCullingParameters(out Rendering.ScriptableCullingParameters cullingParameters);
```

## Declaration

```csharp
public bool TryGetCullingParameters(bool stereoAware,
out Rendering.ScriptableCullingParameters cullingParameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cullingParameters | Resultant culling parameters. |
| stereoAware | Generate single-pass stereo aware culling parameters. |

### Returns

**bool**
Flag indicating whether culling parameters are valid.

### Description

Get culling parameters for a camera.

Returns false if camera is invalid to render (empty viewport rectangle, invalid clip plane setup etc.).  
  
Both left and right stereo eyes are considered in the generated culling parameters when `stereoAware` is `true` and single-pass stereo is enabled.  
  
Additional resources: [ScriptableRenderContext.Cull](Rendering.ScriptableRenderContext.Cull.md), [ScriptableCullingParameters](Rendering.ScriptableCullingParameters.md), [ScriptableRenderContext.SetupCameraProperties](Rendering.ScriptableRenderContext.SetupCameraProperties.md), [ScriptableRenderContext.StartMultiEye](Rendering.ScriptableRenderContext.StartMultiEye.md), [ScriptableRenderContext.StopMultiEye](Rendering.ScriptableRenderContext.StopMultiEye.md), [ScriptableRenderContext.StereoEndRender](Rendering.ScriptableRenderContext.StereoEndRender.md).
