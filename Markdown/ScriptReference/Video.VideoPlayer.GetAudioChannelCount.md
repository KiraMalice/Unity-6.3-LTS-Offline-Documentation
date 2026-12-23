---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.GetAudioChannelCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.GetAudioChannelCount.html"
source_sha256: 3c0712ada9fbd489079afb7cc2d785058702c9e0d7fa438bd6f0b3af8a7b05a2
---

# [VideoPlayer](Video.VideoPlayer.md).GetAudioChannelCount

## Declaration

```csharp
public ushort GetAudioChannelCount(ushort trackIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| trackIndex | Index for the audio track being queried. |

### Returns

**ushort**
Number of audio channels.

### Description

The number of audio channels in the specified audio track.

For URL sources, this will only be set once the source preparation is completed. See [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md).
