---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-renderMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-renderMode.html"
source_sha256: 4a0233788ce8a62408aca300f052b861371c3e0d1cf70ec085cf7f495ebac07a
---

# [VideoPlayer](Video.VideoPlayer.md).renderMode

## Declaration

```csharp
public Video.VideoRenderMode renderMode;
```

### Description

Where the video content will be drawn.

This gets automatically set to the most appropriate value when creating a [VideoPlayer](Video.VideoPlayer.md). For example, adding a [VideoPlayer](Video.VideoPlayer.md) on a [Camera](Camera.md) will result in the [VideoPlayer](Video.VideoPlayer.md) initializing its target to be the [Camera](Camera.md) background.
