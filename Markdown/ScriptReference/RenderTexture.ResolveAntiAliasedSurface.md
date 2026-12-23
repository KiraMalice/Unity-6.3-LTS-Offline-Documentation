---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture.ResolveAntiAliasedSurface.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture.ResolveAntiAliasedSurface.html"
source_sha256: bb5b3bf340f163de6522807a1d7b48b3c78fc74c6391385a12c960a7182e9d24
---

# [RenderTexture](RenderTexture.md).ResolveAntiAliasedSurface

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public void ResolveAntiAliasedSurface();
```

## Declaration

```csharp
public void ResolveAntiAliasedSurface(RenderTexture target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The render texture to resolve into. If set, the target render texture must have the same dimensions and format as the source. |

### Description

Force an antialiased render texture to be resolved.

If an antialiased render texture has the [bindTextureMS](RenderTexture-bindTextureMS.md) flag set, it will not be automatically resolved. Sometimes, it's useful to have both the resolved and the unresolved version of the texture at different stages of the pipeline.
If the target parameter is omitted, the render texture will be resolved into itself.
