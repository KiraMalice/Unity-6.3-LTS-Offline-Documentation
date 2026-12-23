---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-spatialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-spatialize.html"
source_sha256: 841f78a60af46816b440a738b5a942b876de65ebdbd77b148d903b29272a239c
---

# [AudioSource](AudioSource.md).spatialize

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public bool spatialize;
```

### Description

Enables or disables spatialization.

Custom spatializer effects improve the realism of sound propagation by incorporating the binaural head-related transfer function (HRTF) such that the listener can better sense the directionality of the sound through the filtering of the head and the micro-delays between the ears. Unity supports custom spatialization effects as optional plugins through the native audio plugin system, and in case such plugins are present, will show a "Spatialize" checkbox on the AudioSource that corresponds to this property. If no plugin is present (and selected in the project audio settings), attempts to set this property to true will fail with a warning.
