---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoAudioOutputMode.APIOnly.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoAudioOutputMode.APIOnly.html"
source_sha256: 90a617af0d58b48b964c46fd0e9827ec9526c88df359f6cc097544daba92c751
---

# [VideoAudioOutputMode](Video.VideoAudioOutputMode.md).APIOnly

## Declaration

```csharp

```

### Description

Send the embedded audio to the associated [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).

Use this setting if you want to use Unity scripting to alter the video’s raw audio data. This is useful if you want direct, low-level control over the audio, or to analyse the data.
Since the audio data goes through scripts instead of to the system's speakers or an Audio Mixer, the audio won't automatically play or be heard by the user. Therefore, if you want audio playback, you need to implement a way to process and output the data to suit your needs (via third-party plugins or custom implementations.
