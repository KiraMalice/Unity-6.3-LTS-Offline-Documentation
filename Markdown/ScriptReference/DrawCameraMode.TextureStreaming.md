---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DrawCameraMode.TextureStreaming.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DrawCameraMode.TextureStreaming.html"
source_sha256: 72804a373526bf2b772a4887602670ab0fc36dc2407e8b9bd3d066a1ad88cc6b
---

# [DrawCameraMode](DrawCameraMode.md).TextureStreaming

## Declaration

```csharp

```

### Description

The camera is set to run in texture streaming debug mode.

In debug mode, a green tint on the texture indicates mipmaps were dropped/discarded but the mipmap level is still sufficient for rendering on screen (the color will be brighter when more mipmaps are dropped, indicating a saving in GPU memory use). A Red tinted texture indicates texture memory restrictions have resulted in the desired mipmap being dropped (the brighter the tint, the further from desired value) and the mipmap level is no longer sufficient to maintain visual quality. No tint indicates that the mipmap level has not changed from its original value.
