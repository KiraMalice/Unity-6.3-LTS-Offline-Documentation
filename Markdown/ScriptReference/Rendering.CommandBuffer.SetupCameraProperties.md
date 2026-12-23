---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetupCameraProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetupCameraProperties.html"
source_sha256: 52f8b733b21f64c20397e034e99d231d7bb737e6daf77d0c1992a583c69da25d
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetupCameraProperties

## Declaration

```csharp
public void SetupCameraProperties(Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | Camera to setup shader variables for. |

### Description

Schedules the setup of Camera specific global Shader variables.

This function sets up view, projection and clipping planes global shader variables. This command is essentially the same to [ScriptableRenderContext.SetupCameraProperties](Rendering.ScriptableRenderContext.SetupCameraProperties.md).
