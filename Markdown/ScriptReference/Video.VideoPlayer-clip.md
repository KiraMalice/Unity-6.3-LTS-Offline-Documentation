---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-clip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-clip.html"
source_sha256: 471320fcdf19aa3b07c534f1481d8d8b5f53ece3b1d35256f73207640cf79f90
---

# [VideoPlayer](Video.VideoPlayer.md).clip

## Declaration

```csharp
public Video.VideoClip clip;
```

### Description

The clip being played by the [VideoPlayer](Video.VideoPlayer.md).

The [VideoPlayer](Video.VideoPlayer.md) may reference both a clip and a URL at the same time. The last one that was set takes precedence.
Setting this to `null` will stop any currently prepared playback.  
  
**Note:** Not supported on WebGL. Only [VideoPlayer.url](Video.VideoPlayer-url.md) is supported on this platform.
