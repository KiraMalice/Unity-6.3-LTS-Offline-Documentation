---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CopyTextureSupport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CopyTextureSupport.html"
source_sha256: 86e8a0bbd3c2173cc559edc9edd69b15d29534fe89e29a587a9f6811faa1cfec
---

# CopyTextureSupport

enumeration

## Declaration

```csharp

```

### Description

Support for various [Graphics.CopyTexture](Graphics.CopyTexture.md) cases.

Most modern platforms and graphics APIs support quite flexible texture copy (e.g. copy from a [RenderTexture](RenderTexture.md)
into a [Cubemap](Cubemap.md) face). However some older systems might not support certain parts of texture copy functionality.
This enum indicates support for this. Use [SystemInfo.copyTextureSupport](SystemInfo-copyTextureSupport.md) to check for support before
calling [Graphics.CopyTexture](Graphics.CopyTexture.md).  
  
Direct3D11, DirectD12, Metal and PS4 platforms generally support flexible texture copy (all CopyTextureSupport flags are set).  
  
OpenGL supports flexible texture copy since OpenGL 4.3; OpenGL ES supports flexible texture copy since OpenGL ES 3.1 with Android Extension Pack; on earlier versions there's no copy support right now ([CopyTextureSupport.None](Rendering.CopyTextureSupport.None.md)).  
  
Direct3D9 systems have somewhat limited texture copy support (can't copy 3D textures, and can't copy between
textures and render textures).  
  
WebGL currently do not have texture copy support ([CopyTextureSupport.None](Rendering.CopyTextureSupport.None.md)).  
  
Additional resources: [Graphics.CopyTexture](Graphics.CopyTexture.md), [SystemInfo.copyTextureSupport](SystemInfo-copyTextureSupport.md).

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.CopyTextureSupport.None.md) | No support for Graphics.CopyTexture. |
| [Basic](Rendering.CopyTextureSupport.Basic.md) | Basic Graphics.CopyTexture support. |
| [Copy3D](Rendering.CopyTextureSupport.Copy3D.md) | Support for Texture3D in Graphics.CopyTexture. |
| [DifferentTypes](Rendering.CopyTextureSupport.DifferentTypes.md) | Support for Graphics.CopyTexture between different texture types. |
| [TextureToRT](Rendering.CopyTextureSupport.TextureToRT.md) | Support for Texture to RenderTexture copies in Graphics.CopyTexture. |
| [RTToTexture](Rendering.CopyTextureSupport.RTToTexture.md) | Support for RenderTexture to Texture copies in Graphics.CopyTexture. |
