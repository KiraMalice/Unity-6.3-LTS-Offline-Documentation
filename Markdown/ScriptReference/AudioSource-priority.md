---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-priority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-priority.html"
source_sha256: 4078a317d7944d570beabc91edaf01cb3c0e2e51513fe07268e6da7226bea7d5
---

# [AudioSource](AudioSource.md).priority

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public int priority;
```

### Description

Sets the priority of the [AudioSource](AudioSource.md).

Unity virtualizes AudioSources when the number of active AudioSources exceeds the limit set by your project's maximum real voices. Real voices are audio sources that are audible in the scene.
When Unity virtualizes an [AudioSource](AudioSource.md), it mutes the source while tracking its playback position and state, allowing it to resume playback if its priority or volume becomes higher than another audio source. Unity virtualizes [AudioSource](AudioSource.md) instances with the lowest priority first. If two sounds have the same priority, Unity virtualizes the one with the lower volume. Priority is an integer between 0 (highest priority) and 256 (lowest priority).  
  
To change the value of the maximum number of real or virtual voices:

1. In the menu go to **Edit** > **Project Settings** > **Audio**.
2. Set **Maximum Real Voices** and **Maximum Virtual Voices** to your preferred values

**WebGL:** This setting doesn't affect WebGL because there is no limit on the number of audio channels in the WebGL platform.
