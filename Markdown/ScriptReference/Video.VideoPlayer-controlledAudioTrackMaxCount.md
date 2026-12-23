---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-controlledAudioTrackMaxCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-controlledAudioTrackMaxCount.html"
source_sha256: c582cc48433f7dc8c5db470094aaf528fea1a2aad91ae15869937e975da9ea71
---

# [VideoPlayer](Video.VideoPlayer.md).controlledAudioTrackMaxCount

## Declaration

```csharp
public static ushort controlledAudioTrackMaxCount;
```

### Description

Maximum number of audio tracks that can be controlled. (Read Only)

When playing audio from a URL, the number of audio tracks is not known in advance. It is up to the user to specify the number of controlled audio tracks through [VideoPlayer.controlledAudioTrackCount](Video.VideoPlayer-controlledAudioTrackCount.md). Other tracks will be ignored and silenced. In this scenario, [VideoPlayer.audioTrackCount](Video.VideoPlayer-audioTrackCount.md) will be set to the actual number of tracks during playback, after preparation is complete.  
  
Additional resources: [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md).
