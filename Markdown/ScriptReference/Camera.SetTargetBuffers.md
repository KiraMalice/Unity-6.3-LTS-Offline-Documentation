---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.SetTargetBuffers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.SetTargetBuffers.html"
source_sha256: bf8b3945a1fd3d421ea5fecaaf510f5652f9efbe6bf1af2c7b88c01b7410cfc0
---

# [Camera](Camera.md).SetTargetBuffers

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public void SetTargetBuffers(RenderBuffer colorBuffer,
RenderBuffer depthBuffer);
```

## Declaration

```csharp
public void SetTargetBuffers(RenderBuffer[] colorBuffer,
RenderBuffer depthBuffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colorBuffer | The RenderBuffer(s) to which color information will be rendered. |
| depthBuffer | The RenderBuffer to which depth information will be rendered. |

### Description

Sets the Camera to render to the chosen buffers of one or more RenderTextures.

Additional resources: [RenderBuffer](RenderBuffer.md), [RenderTexture](RenderTexture.md), [targetTexture](Camera-targetTexture.md).
