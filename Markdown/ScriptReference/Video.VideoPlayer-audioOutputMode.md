---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-audioOutputMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-audioOutputMode.html"
source_sha256: c384dc8d735643a0dc02339464b5f6a21b19cd6515d64bc9d4296252a6b4468c
---

# [VideoPlayer](Video.VideoPlayer.md).audioOutputMode

## Declaration

```csharp
public Video.VideoAudioOutputMode audioOutputMode;
```

### Description

Destination for the audio embedded in the video.

**Note:** WebGL only fully supports [VideoAudioOutputMode.None](Video.VideoAudioOutputMode.None.md) and [VideoAudioOutputMode.Direct](Video.VideoAudioOutputMode.Direct.md). If you set the output mode to [VideoAudioOutputMode.AudioSource](Video.VideoAudioOutputMode.AudioSource.md), Unity ignores all AudioSource fields except mute. This is because 3D spatialization of video playback is not available on the web.
