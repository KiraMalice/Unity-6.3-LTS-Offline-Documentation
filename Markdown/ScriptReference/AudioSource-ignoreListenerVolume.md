---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-ignoreListenerVolume.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-ignoreListenerVolume.html"
source_sha256: c4f38b97cabcddae9e929fd8bef2e67553befc89b2cd0123de5d7b55d97ea449
---

# [AudioSource](AudioSource.md).ignoreListenerVolume

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public bool ignoreListenerVolume;
```

### Description

This makes the audio source not take into account the volume of the audio listener.

Enable this when playing back music.
When playing back music you want a separate setting which is unaffected by the normal sound effects volume.
