---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-targetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-targetTexture.html"
source_sha256: 3f508c452dd79b87c9a7f2812fa12b213c50bed2f508f38728c77e95cda369e9
---

# [Camera](Camera.md).targetTexture

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public RenderTexture targetTexture;
```

### Description

Destination render texture.

Usually cameras render directly to screen, but for some effects it is useful to make
a camera render into a texture. This is done by creating a [RenderTexture](RenderTexture.md) object
and setting it as [targetTexture](Camera-targetTexture.md) on the camera. The camera will then render into
that texture.  
  
When targetTexture is `null`, camera renders to screen.  
  
When rendering into a texture, the camera always renders into the whole texture; effectively
[rect](Camera-rect.md) and [pixelRect](Camera-pixelRect.md) are ignored.  
  
It is also possible to make camera render into separate [RenderBuffers](RenderBuffer.md), or into
multiple textures at once, using [SetTargetBuffers](Camera.SetTargetBuffers.md) function.  
  
Additional resources: [RenderTexture](RenderTexture.md), [SetTargetBuffers](Camera.SetTargetBuffers.md).
