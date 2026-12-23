---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.GetTargetAudioSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.GetTargetAudioSource.html"
source_sha256: e95b42a43660856be3c7fc20e343da32def65d0af4e1b1a50e0f274904e2353e
---

# [VideoPlayer](Video.VideoPlayer.md).GetTargetAudioSource

## Declaration

```csharp
public AudioSource GetTargetAudioSource(ushort trackIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| trackIndex | Index of the audio track for which the [AudioSource](AudioSource.md) is wanted. |

### Returns

**AudioSource**
The source associated with the audio track.

### Description

Gets the [AudioSource](AudioSource.md) that will receive audio samples for the specified track if [VideoPlayer.audioOutputMode](Video.VideoPlayer-audioOutputMode.md) is set to [VideoAudioOutputMode.AudioSource](Video.VideoAudioOutputMode.AudioSource.md).
