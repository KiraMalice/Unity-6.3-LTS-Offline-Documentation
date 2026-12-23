---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-frameRate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-frameRate.html"
source_sha256: 6ebfccf85fb0305695aa5c018d20792f4804cf7ac24a790ef199c9254eeb29c0
---

# [VideoPlayer](Video.VideoPlayer.md).frameRate

## Declaration

```csharp
public float frameRate;
```

### Description

The frame rate of the clip or URL in frames/second. (Read Only)

For URL sources, this is only set once the source preparation is completed. See [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md). This property is most accurate after the video does a complete playthrough.   
  
**Note:** On WebGL, the frame rate is always set to 24FPS because the underlying implementation, the javascript API for HTML5 <video>, does not expose frame rate information.
