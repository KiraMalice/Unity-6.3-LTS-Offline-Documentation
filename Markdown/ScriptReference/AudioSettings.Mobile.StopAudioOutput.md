---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSettings.Mobile.StopAudioOutput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSettings.Mobile.StopAudioOutput.html"
source_sha256: 579c8fe701017043c292f35154b51e923c52bfa77e12f95e4a116a59c13db2b8
---

# [AudioSettings.Mobile](AudioSettings.Mobile.md).StopAudioOutput

[Switch to Manual](../Manual/class-AudioSettings.md "Go to AudioSettings Component in the Manual")

## Declaration

```csharp
public static void StopAudioOutput();
```

### Description

Stops audio thread on Android/iOS.

Has no effect if audio output thread is not running.  
  
**Note**: When audio output thread is stopped [AudioSource.time](AudioSource-time.md), [AudioSource.timeSamples](AudioSource-timeSamples.md) and [AudioSettings.dspTime](AudioSettings-dspTime.md) are not changing.
At the same time [AudioSource.isPlaying](AudioSource-isPlaying.md) remains true if it was true before stopping audio output thread.
Also [MonoBehaviour.OnAudioFilterRead](MonoBehaviour.OnAudioFilterRead.md) callback, Native Audio Plugins callbacks and Audio Spatializer callbacks are not being called.
