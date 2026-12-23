---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.BlitMultiTap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.BlitMultiTap.html"
source_sha256: 34923edfcc18eaab4caac1096d0f38b091af0a8f2f432568aa59d62579da673d
---

# [Graphics](Graphics.md).BlitMultiTap

## Declaration

```csharp
public static void BlitMultiTap(Texture source,
RenderTexture dest,
Material mat,
params Vector2[] offsets);
```

## Declaration

```csharp
public static void BlitMultiTap(Texture source,
RenderTexture dest,
Material mat,
int destDepthSlice,
params Vector2[] offsets);
```

## Declaration

```csharp
public static void BlitMultiTap(Texture source,
Rendering.GraphicsTexture dest,
Material mat,
params Vector2[] offsets);
```

## Declaration

```csharp
public static void BlitMultiTap(Texture source,
Rendering.GraphicsTexture dest,
Material mat,
int destDepthSlice,
params Vector2[] offsets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | Source texture. |
| dest | Destination [RenderTexture](RenderTexture.md), [GraphicsTexture](Rendering.GraphicsTexture.md), or `null` to blit directly to screen. |
| mat | Material to use for copying. Material's shader should do some post-processing effect. |
| offsets | Variable number of filtering offsets. Offsets are given in pixels. |
| destDepthSlice | The texture array destination slice to blit to. |

### Description

Copies source texture into destination, for multi-tap shader.

This is mostly used for implementing some [post-processing effects](../Manual/PostProcessingOverview.md). For example,
Gaussian or iterative Cone blurring samples source texture at multiple different locations.  
  
BlitMultiTap sets `dest` to be the active render target (changing [RenderTexture.active](RenderTexture-active.md) and [GraphicsTexture.active](Rendering.GraphicsTexture-active.md)), sets `source` as
`_MainTex` property on the material, and draws a full-screen quad. Each vertex of the quad
has multiple texture coordinates set up, offset by `offsets` pixels.  
  
BlitMultiTap has the same limitations as [Graphics.Blit](Graphics.Blit.md).  
  
Additional resources: [Graphics.Blit](Graphics.Blit.md), [post-processing effects](../Manual/PostProcessingOverview.md).
