---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-targetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-targetTexture.html"
source_sha256: 342baa60e7586ed06310f04c81a6db41b5d17cea8d44f09de270256dfa0d44da
---

# [VideoPlayer](Video.VideoPlayer.md).targetTexture

## Declaration

```csharp
public RenderTexture targetTexture;
```

### Description

[RenderTexture](RenderTexture.md) to draw to when [VideoPlayer.renderMode](Video.VideoPlayer-renderMode.md) is set to [VideoRenderMode.RenderTexture](Video.VideoRenderMode.RenderTexture.md).

If the [RenderTexture](RenderTexture.md) is of [TextureDimension.Tex2D](Rendering.TextureDimension.Tex2D.md) the video frames will be drawn directly into this target. For optimal performance, [RenderTexture.width](RenderTexture-width.md) and [RenderTexture.height](RenderTexture-height.md) should match those of the video media exactly.  
  
If the [RenderTexture](RenderTexture.md) is of [TextureDimension.Cube](Rendering.TextureDimension.Cube.md) the video frames will be interpreted as a cubemap in one of the 4 supported layouts (horizontal or vertical orientation of a cross or strip layout) based on video aspect ratio. The cubemap faces of the video frame are drawn to the 6 faces of the [RenderTexture](RenderTexture.md). For a one-to-one pixel mapping, [RenderTexture.width](RenderTexture-width.md) and [RenderTexture.height](RenderTexture-height.md) should match the size of the individual faces contained within the video media's cubemap (eg. for a 2048x1536 horizontal cross cubemap video, the [RenderTexture](RenderTexture.md) cube size should be set to 512x512).
