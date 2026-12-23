---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.StartMultiEye.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.StartMultiEye.html"
source_sha256: ffd3ab3a21555893cf91c110d0e2f0fe9963c502739bd2c017333a882226c98a
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).StartMultiEye

## Declaration

```csharp
public void StartMultiEye(Camera camera);
```

## Declaration

```csharp
public void StartMultiEye(Camera camera,
int eye);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | Camera to enable stereo rendering on. |
| eye | The current eye to be rendered. |

### Description

Schedules a fine-grained beginning of stereo rendering on the ScriptableRenderContext.

Activates stereo rendering on the [ScriptableRenderContext](Rendering.ScriptableRenderContext.md) and `camera`. When used in conjunction with [StopMultiEye](Rendering.ScriptableRenderContext.StopMultiEye.md), these APIs provide fine-grained control of which draw calls are multi-plexed for stereo purposes. For example, you would wrap your opaque and transparent passes with [StartMultiEye](Rendering.ScriptableRenderContext.StartMultiEye.md) and [StopMultiEye](Rendering.ScriptableRenderContext.StopMultiEye.md), but you could exclude your shadow rendering.  
  
Note that only draws are affected by this API. Compute work is not automatically adjusted for stereo, therefore, per-eye compute work must be manually generated.  
  
Additional resources: [StopMultiEye](Rendering.ScriptableRenderContext.StopMultiEye.md), [SetupCameraProperties](Rendering.ScriptableRenderContext.SetupCameraProperties.md), [StereoEndRender](Rendering.ScriptableRenderContext.StereoEndRender.md), CullingResults.GetCullingParameters.
