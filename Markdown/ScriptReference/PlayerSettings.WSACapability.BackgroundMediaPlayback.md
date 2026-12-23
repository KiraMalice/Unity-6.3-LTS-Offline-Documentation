---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSACapability.BackgroundMediaPlayback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSACapability.BackgroundMediaPlayback.html"
source_sha256: b1baa641a894815ddfafe56ec38426d807452462f1c874eda3fce1d2f8a287c0
---

# [PlayerSettings.WSACapability](PlayerSettings.WSACapability.md).BackgroundMediaPlayback

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp

```

### Description

Allows your application to continue media playback while the application is in the background.

Enabling this option changes the behavior of media-specific APIs like the [MediaPlayer](https://docs.microsoft.com/en-us/uwp/api/Windows.Media.Playback.MediaPlayer?redirectedfrom=MSDN&view=winrt-19041) and [AudioGraph](https://docs.microsoft.com/en-us/uwp/api/Windows.Media.Audio.AudioGraph?redirectedfrom=MSDN&view=winrt-19041) classes to enable media playback while your application is in the background. If the application moves to the background, all active audio streams from the application continue to be audible. Additionally, the application lifetime extends while the audio plays.
