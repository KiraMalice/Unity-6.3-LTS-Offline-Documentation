---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-frameCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-frameCount.html"
source_sha256: 1b5d3f0d162b675abd1abef642556aad8de03c17b44cd12e76e909cf6540c19b
---

# [VideoPlayer](Video.VideoPlayer.md).frameCount

## Declaration

```csharp
public ulong frameCount;
```

### Description

Number of frames in the current video content. (Read Only)

This value may be adjusted as the frameCount changes during playback. The value is most accurate after the video completes a full playthrough.   
  
For URL sources, this will only be set once the source preparation is completed. See [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md).  
  
**Note:** On WebGL, because the frame rate is not known, the frame count assumes a rate of 24FPS. See [VideoPlayer.frameRate](Video.VideoPlayer-frameRate.md).
