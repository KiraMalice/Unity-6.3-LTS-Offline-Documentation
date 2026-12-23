---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoRenderMode.APIOnly.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoRenderMode.APIOnly.html"
source_sha256: 458a05b09ac666afe6c22ecd6c8c8c6a80ec43c7f68687208e038e71c52774cd
---

# [VideoRenderMode](Video.VideoRenderMode.md).APIOnly

## Declaration

```csharp

```

### Description

Don't draw the video content anywhere, but still make it available via the VideoPlayer's texture property in the API.

You can use this render mode to play the video into a Canvas' RawImage. You can assign the [VideoPlayer.texture](Video.VideoPlayer-texture.md) directly to [RawImage texture](https://docs.unity3d.com/Packages/com.unity.ugui@3.0/manual/script-RawImage.html). This lets you use video in your UI elements or any place where the API allows a texture to be assigned.
