---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.DrawOcclusionMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.DrawOcclusionMesh.html"
source_sha256: 3661862386b77f801215348f17a8a0b1d414895f32bc58caab105d7391b10c09
---

# [CommandBuffer](Rendering.CommandBuffer.md).DrawOcclusionMesh

## Declaration

```csharp
public void DrawOcclusionMesh(RectInt normalizedCamViewport);
```

### Parameters

| Parameter | Description |
| --- | --- |
| normalizedCamViewport | The viewport of the camera currently being rendered. |

### Description

Adds a command onto the commandbuffer to draw the VR Device's occlusion mesh to the current render target.

Commands in the rendering command buffer are lower-level graphics operations that can be sequenced in scripting. This command in particular is used to render an occlusion mesh provided by the active VR Device.
Call this method before other rendering methods to prevent rendering of objects that are outside the VR device's visible regions.  
  
Additional resources: [XRSettings.useOcclusionMesh](XR.XRSettings-useOcclusionMesh.md) and [XRSettings.occlusionMaskScale](XR.XRSettings-occlusionMaskScale.md)
