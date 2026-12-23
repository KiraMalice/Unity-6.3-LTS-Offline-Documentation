---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderTargetIdentifier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderTargetIdentifier.html"
source_sha256: aa6f2dd4952dc3f31fd1c641ec23bed3305c9de12e044181ed65f6111886e438
---

# RenderTargetIdentifier

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Identifies a [RenderTexture](RenderTexture.md) for a [CommandBuffer](Rendering.CommandBuffer.md).

Render textures can be identified in a number of ways, for example a [RenderTexture](RenderTexture.md) object, or one of built-in render textures ([BuiltinRenderTextureType](Rendering.BuiltinRenderTextureType.md)), or a temporary render texture with a name (that was created using [CommandBuffer.GetTemporaryRT](Rendering.CommandBuffer.GetTemporaryRT.md)).  
  
This struct serves as a way to identify them, and has implicit conversion operators so that in most cases you can save some typing.  
  
Additional resources: [CommandBuffer](Rendering.CommandBuffer.md).

### Static Properties

| Property | Description |
| --- | --- |
| [AllDepthSlices](Rendering.RenderTargetIdentifier.AllDepthSlices.md) | All depth-slices of the render resource are bound for rendering. For textures which are neither array nor 3D, the default slice is bound. |
| [Invalid](Rendering.RenderTargetIdentifier.Invalid.md) | Invalid RenderTargetIdentifier. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RenderTargetIdentifier](Rendering.RenderTargetIdentifier-ctor.md) | Creates a render target identifier. |
