---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoRenderMode.RenderTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoRenderMode.RenderTexture.html"
source_sha256: 9b9fa3c351e80ffb39765d189558a530f3de22faa73929d77990b5b55806d7ec
---

# [VideoRenderMode](Video.VideoRenderMode.md).RenderTexture

## Declaration

```csharp

```

### Description

Draw video content into a RenderTexture.

Use this setting to play your video on a 3D surface in your scene. For example, you can use this to show videos on TV/computer screens in your scene.
You can display your video on multiple objects that share the same RenderTexture. You can also use this to add post-processing effects and shaders to your video content. If you want to show the video on one object, it might be more efficient to use MaterialOverride instead.
When you use this mode, if the target RenderTexture has the same resolution as the content played by the VideoPlayer, this will enable an internal optimization that saves a texture copy, which skips unnecessary steps and improves performance.
