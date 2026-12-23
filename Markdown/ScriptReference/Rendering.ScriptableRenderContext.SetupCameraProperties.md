---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.SetupCameraProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.SetupCameraProperties.html"
source_sha256: dd3abd3805977459bd2d0c370a78596d68a9611949831b85eaddf05d13725720
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).SetupCameraProperties

## Declaration

```csharp
public void SetupCameraProperties(Camera camera,
bool stereoSetup);
```

## Declaration

```csharp
public void SetupCameraProperties(Camera camera,
bool stereoSetup,
int eye);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | Camera to setup shader variables for. |
| stereoSetup | Set up the stereo shader variables and state. |
| eye | The current eye to be rendered. |

### Description

Schedules the setup of Camera specific global Shader variables.

This function sets up view, projection and clipping planes global shader variables.  
  
Additionally, if `stereoSetup` is set to true, and single-pass stereo is enabled, stereo-specific shader variables and state are configured.  
  
Additional resources: [StartMultiEye](Rendering.ScriptableRenderContext.StartMultiEye.md), [StopMultiEye](Rendering.ScriptableRenderContext.StopMultiEye.md), [StereoEndRender](Rendering.ScriptableRenderContext.StereoEndRender.md), CullingResults.GetCullingParameters.
