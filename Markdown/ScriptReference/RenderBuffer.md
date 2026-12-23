---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderBuffer.html"
source_sha256: a55b27b27e3e39f176a60991a880367eedc1d32b4585fde3d3d7088711b7853c
---

# RenderBuffer

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Color or depth buffer part of a [RenderTexture](RenderTexture.md).

A single [RenderTexture](RenderTexture.md) object represents both color and depth buffers,
but many complex rendering algorithms require using the same depth buffer
with multiple color buffers or vice versa.  
  
This class represents either a color or a depth buffer part of a RenderTexture.  
  
Additional resources: [RenderTexture.colorBuffer](RenderTexture-colorBuffer.md), [RenderTexture.depthBuffer](RenderTexture-depthBuffer.md), [Graphics.activeColorBuffer](Graphics-activeColorBuffer.md),
[Graphics.activeDepthBuffer](Graphics-activeDepthBuffer.md), [Graphics.SetRenderTarget](Graphics.SetRenderTarget.md).

### Public Methods

| Method | Description |
| --- | --- |
| [GetNativeRenderBufferPtr](RenderBuffer.GetNativeRenderBufferPtr.md) | Returns the native RenderBuffer: an opaque pointer to a Unity struct that you can use with Unity's low-level native plug-in interface. |
