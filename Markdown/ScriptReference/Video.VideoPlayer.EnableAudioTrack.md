---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.EnableAudioTrack.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.EnableAudioTrack.html"
source_sha256: 78ddb4dd2155400f3af0a417b1dfc907b7de5ce4ea7ecc35a333c4d0854ed7d3
---

# [VideoPlayer](Video.VideoPlayer.md).EnableAudioTrack

## Declaration

```csharp
public void EnableAudioTrack(ushort trackIndex,
bool enabled);
```

### Parameters

| Parameter | Description |
| --- | --- |
| trackIndex | Index of the audio track to enable/disable. |
| enabled | `True` for enabling the track. `False` for disabling the track. |

### Description

Enable/disable audio track decoding. Only effective when the [VideoPlayer](Video.VideoPlayer.md) is not currently playing.

Disabling audio tracks helps save processing resources by disabling audio decoding completely. This is different to muting a track during playback, which turns the audio track volume to 0 but still decodes the audio samples.
