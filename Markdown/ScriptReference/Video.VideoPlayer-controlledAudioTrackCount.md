---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-controlledAudioTrackCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-controlledAudioTrackCount.html"
source_sha256: 42fc2d1caeabc9cdcbb1d3d2b99a6b13a8d0a0d581a39105e54ee76004ebdf7e
---

# [VideoPlayer](Video.VideoPlayer.md).controlledAudioTrackCount

## Declaration

```csharp
public ushort controlledAudioTrackCount;
```

### Description

Number of audio tracks that this [VideoPlayer](Video.VideoPlayer.md) will take control of.

The other audio tracks will be silent. The maximum allowed number of tracks is defined by [VideoPlayer.controlledAudioTrackMaxCount](Video.VideoPlayer-controlledAudioTrackMaxCount.md).  
  
The actual number of audio tracks cannot be known in advance when playing URLs, which is why this value is independent of the [VideoPlayer.audioTrackCount](Video.VideoPlayer-audioTrackCount.md) property.
