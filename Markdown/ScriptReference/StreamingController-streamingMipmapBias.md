---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StreamingController-streamingMipmapBias.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StreamingController-streamingMipmapBias.html"
source_sha256: 0e4d37e0713e0fba67d96c6397038e185bc03eb0d02e582c6d26617153753175
---

# [StreamingController](StreamingController.md).streamingMipmapBias

## Declaration

```csharp
public float streamingMipmapBias;
```

### Description

Offset applied to the mipmap level chosen by the texture streaming system for any textures visible from this camera. This Offset can take either a positive or negative value.

When texture streaming is active, Unity loads mipmap levels for textures based on their distance from all active cameras. This bias is added to all textures visible from this camera and allows you to force smaller or larger mipmap levels to be loaded for textures visible from this camera.
