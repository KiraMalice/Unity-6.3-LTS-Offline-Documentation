---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSpeakerMode.Mode7point1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSpeakerMode.Mode7point1.html"
source_sha256: 1b86873fe6bb05006f408a2f8307e940a364a06151c52a544681c2c707344a40
---

# [AudioSpeakerMode](AudioSpeakerMode.md).Mode7point1

## Declaration

```csharp

```

### Description

The Surround 7.1 speaker setup which contains eight channels.

The Surround 7.1 speaker mode contains eight channels:

- Front left
- Front right
- Front center
- Low-Frequency Effects (LFE subwoofer)
- Side left
- Side right
- Rear left
- Rear right

If a device doesn't support this speaker mode, Unity typically falls back to [AudioSpeakerMode.Mode5point1](AudioSpeakerMode.Mode5point1.md) or [AudioSpeakerMode.Stereo](AudioSpeakerMode.Stereo.md). This speaker mode is common for high-end PC or console setups, TV, movies, theaters, home cinemas, and more.  
  
Pros:   
  
- 7.1 provides better immersion because of all the angles covered.   
  
Cons:

- Fewer devices support this speaker mode.
- You need to test it more.
- 7.1 uses more CPU resources than modes with fewer channels.
