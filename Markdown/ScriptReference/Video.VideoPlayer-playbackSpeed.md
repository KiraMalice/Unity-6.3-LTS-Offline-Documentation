---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-playbackSpeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-playbackSpeed.html"
source_sha256: 657e5ed30cf0037ba9b986cf9a384a6a3041038487c8e1711991020c9f616cc3
---

# [VideoPlayer](Video.VideoPlayer.md).playbackSpeed

## Declaration

```csharp
public float playbackSpeed;
```

### Description

Factor by which the basic playback rate will be multiplied.

Only works if [VideoPlayer.canSetPlaybackSpeed](Video.VideoPlayer-canSetPlaybackSpeed.md) is `true`. Setting this to 2.0 will play the clip twice as fast as its normal speed. Support for negative values is platform dependent.
