---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.DefaultFormat.Shadow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.DefaultFormat.Shadow.html"
source_sha256: 08046185df6640bc426c4fd2209ea509463af6f07d1ff2e7a9f7a124541c407e
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [DefaultFormat](Experimental.Rendering.DefaultFormat.md).Shadow

## Declaration

```csharp

```

### Description

Represents the default platform specific shadow format.

To create a [RenderTexture](RenderTexture.md) that can be used as a shadow map, you also need to set the [ShadowSamplingMode](Rendering.ShadowSamplingMode.md) using [RenderTextureDescriptor.shadowSamplingMode](RenderTextureDescriptor-shadowSamplingMode.md).
Unity does this automatically if you call the RenderTexture constructor using the `DefaultFormat.Shadow` format.
