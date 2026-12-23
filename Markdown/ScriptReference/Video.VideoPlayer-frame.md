---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-frame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-frame.html"
source_sha256: 99b9bb167744e18ddf202bb9f4dd72172d95535abb49c43fe813fc1acaaaaa6a
---

# [VideoPlayer](Video.VideoPlayer.md).frame

## Declaration

```csharp
public long frame;
```

### Description

The frame index of the currently available frame in [VideoPlayer.texture](Video.VideoPlayer-texture.md).

The frame index is 0 for the first frame of the clip, 1 for the second frame, and so on. A frame index of -1 indicates that no valid frame is available.  
  
**Note:** On WebGL, because the frame rate is not known, the frame index assumes a rate of 24FPS. See [VideoPlayer.frameRate](Video.VideoPlayer-frameRate.md).
