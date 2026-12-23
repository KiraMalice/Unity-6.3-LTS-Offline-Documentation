---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.StereoEndRender.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.StereoEndRender.html"
source_sha256: 9bd473f1501cdcca909f3101bb39f474407d9b5293584d8478c978e114527f94
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).StereoEndRender

## Declaration

```csharp
public void StereoEndRender(Camera camera);
```

## Declaration

```csharp
public void StereoEndRender(Camera camera,
int eye);
```

## Declaration

```csharp
public void StereoEndRender(Camera camera,
int eye,
bool isFinalPass);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | Camera to indicate completion of stereo rendering. |
| eye | The current eye to be rendered. |

### Description

Schedule notification of completion of stereo rendering on a single frame.

Notify clients that stereo rendering has completed so they can begin any post-render work.  
  
Additionally, this API will reset properties on the `camera` that had been affected by stereo rendering.  
  
Additional resources: [SetupCameraProperties](Rendering.ScriptableRenderContext.SetupCameraProperties.md), [StartMultiEye](Rendering.ScriptableRenderContext.StartMultiEye.md), [StopMultiEye](Rendering.ScriptableRenderContext.StopMultiEye.md), [Camera.TryGetCullingParameters](Camera.TryGetCullingParameters.md).
