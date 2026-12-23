---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureDescriptor-colorFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureDescriptor-colorFormat.html"
source_sha256: 0cdf56bc0b1dd0ac46b30ff9cfb33381eb0cd65e252d90b0a3b3a529bbe62e1c
---

# [RenderTextureDescriptor](RenderTextureDescriptor.md).colorFormat

## Declaration

```csharp
public RenderTextureFormat colorFormat;
```

### Description

The format of the RenderTarget is expressed as a [RenderTextureFormat](RenderTextureFormat.md). Internally, this format is stored as a [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md) compatible with the current system (see [SystemInfo.GetCompatibleFormat](SystemInfo.GetCompatibleFormat.md)). Therefore, if you set a format and immediately get it again, it may return a different result from the one just set.
