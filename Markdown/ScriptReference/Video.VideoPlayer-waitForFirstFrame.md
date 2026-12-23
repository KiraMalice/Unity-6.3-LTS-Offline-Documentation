---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-waitForFirstFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-waitForFirstFrame.html"
source_sha256: 834a06bf7f7701c0b2a26e68742383bb9f3b9c8124f17ef92737483fdc5bb7c1
---

# [VideoPlayer](Video.VideoPlayer.md).waitForFirstFrame

## Declaration

```csharp
public bool waitForFirstFrame;
```

### Description

Determines whether the [VideoPlayer](Video.VideoPlayer.md) will wait for the first frame to be loaded into the texture before starting playback when [VideoPlayer.playOnAwake](Video.VideoPlayer-playOnAwake.md) is on.

When set to `true`, drawing into the target will only start once the [VideoPlayer](Video.VideoPlayer.md) preparation is done and the first frame is available in texture memory. Otherwise, the playback will start immediately even if frames are not ready, leading to the first few frames possibly being skipped.  
  
**Note:** Depending on how long the preparation takes and the underlying platform capabilities, catching up with current time after preparation completes may result in many consecutive skips.
