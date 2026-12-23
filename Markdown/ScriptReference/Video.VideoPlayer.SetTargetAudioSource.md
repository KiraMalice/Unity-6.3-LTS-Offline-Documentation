---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.SetTargetAudioSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.SetTargetAudioSource.html"
source_sha256: a0b533b4713f0c1e895253dfd5d56d111b1d89e64132fb0c4b30dfd94a8c7b08
---

# [VideoPlayer](Video.VideoPlayer.md).SetTargetAudioSource

## Declaration

```csharp
public void SetTargetAudioSource(ushort trackIndex,
AudioSource source);
```

### Parameters

| Parameter | Description |
| --- | --- |
| trackIndex | Index of the audio track to associate with the specified [AudioSource](AudioSource.md). |
| source | [AudioSource](AudioSource.md) to associate with the audio track. |

### Description

Sets the [AudioSource](AudioSource.md) that will receive audio samples for the specified track if this audio target is selected with [VideoPlayer.audioOutputMode](Video.VideoPlayer-audioOutputMode.md).
