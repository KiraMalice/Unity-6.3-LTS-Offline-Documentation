---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSpeakerMode.Mono.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSpeakerMode.Mono.html"
source_sha256: bc146c449f321b4d2c564c7a074e6aa941a8b3ff0986fa7b3557292d349599e4
---

# [AudioSpeakerMode](AudioSpeakerMode.md).Mono

## Declaration

```csharp

```

### Description

The speakers are mono and contain one channel.

The Mono audio speaker mode contains one audio channel (channel count is set to 1).   
  
Mono plays identical audio in the left and right channels, which makes it ideal for users with single-sided deafness, off‑center listening, or a missing/broken earbud. It also works better with many hearing‑assistive devices.  
  
Most devices use [AudioSpeakerMode.Stereo](AudioSpeakerMode.Stereo.md). If the device doesn't support mono, Unity uses stereo and reports the actual mode. The OS might still play mono as the same signal in left and right channels.  
  
Pros:

- Mono works on almost all devices.
- It's simple to mix and test.
- It has low CPU and memory use.
- Users can listen with one earphone without missing audio from other channels.

Cons:

- Mono doesn't have stereo or surround.
- 3D sounds lose direction.
- Sounds can crowd each other in one channel.
- This speaker mode has less spatial immersion.
- LFE information is often dropped in mono.
