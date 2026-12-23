---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.IsAudioTrackEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.IsAudioTrackEnabled.html"
source_sha256: 5038179504e719a96fcffafae3998c3932ecab8d8710eaaa33baa04419d87c8f
---

# [VideoPlayer](Video.VideoPlayer.md).IsAudioTrackEnabled

## Declaration

```csharp
public bool IsAudioTrackEnabled(ushort trackIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| trackIndex | Index of the audio track being queried. |

### Returns

**bool**
Returns `true` if decoding for the specified audio track is enabled.

### Description

Whether decoding for the specified audio track is enabled. See [VideoPlayer.EnableAudioTrack](Video.VideoPlayer.EnableAudioTrack.md) for distinction with mute.
