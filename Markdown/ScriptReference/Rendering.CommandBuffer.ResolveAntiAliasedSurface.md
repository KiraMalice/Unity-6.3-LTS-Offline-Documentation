---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.ResolveAntiAliasedSurface.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.ResolveAntiAliasedSurface.html"
source_sha256: f4754f9fed94a3776d48331278c63795e25d3b2729f7e55857e6c22617469fc6
---

# [CommandBuffer](Rendering.CommandBuffer.md).ResolveAntiAliasedSurface

## Declaration

```csharp
public void ResolveAntiAliasedSurface(RenderTexture rt,
RenderTexture target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rt | The antialiased render texture to resolve. |
| target | The render texture to resolve into. If set, the target render texture must have the same dimensions and format as the source. |

### Description

Force an antialiased render texture to be resolved.

If an antialiased render texture has the [bindTextureMS](RenderTexture-bindTextureMS.md) flag set, it will not be automatically resolved. Sometimes, it's useful to have both the resolved and the unresolved version of the texture at different stages of the pipeline.
If the target parameter is omitted, the render texture will be resolved into itself.
