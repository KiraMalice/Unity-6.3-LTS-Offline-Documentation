---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Video.VideoPlayerExtensions.GetAudioSampleProvider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Video.VideoPlayerExtensions.GetAudioSampleProvider.html"
source_sha256: 814736bc6c92a6fd376a5e7abcd57b939ac3439a8d022a1d146c5dac4d1c0b1b
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [VideoPlayerExtensions](Experimental.Video.VideoPlayerExtensions.md).GetAudioSampleProvider

## Declaration

```csharp
public static Experimental.Audio.AudioSampleProvider GetAudioSampleProvider(Video.VideoPlayer vp,
ushort trackIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vp | The "this" pointer for the extension method. |
| trackIndex | The audio track index for which the sample provider is queried. |

### Returns

**AudioSampleProvider**
The sample provider for the specified track.

### Description

Return the [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md) for the specified track, used to receive audio samples during playback.

The sample provider can only be obtained when [VideoPlayer.audioOutputMode](Video.VideoPlayer-audioOutputMode.md) is set to [VideoAudioOutputMode.APIOnly](Video.VideoAudioOutputMode.APIOnly.md).
