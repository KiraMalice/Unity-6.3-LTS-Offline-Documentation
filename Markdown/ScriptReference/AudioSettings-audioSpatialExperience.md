---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSettings-audioSpatialExperience.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSettings-audioSpatialExperience.html"
source_sha256: b23865233cfe629bae187d3b18027dadb97a3ac4ad2dde01998db969c0824789
---

# [AudioSettings](AudioSettings.md).audioSpatialExperience

[Switch to Manual](../Manual/class-AudioSettings.md "Go to AudioSettings Component in the Manual")

## Declaration

```csharp
public static AudioSpatialExperience audioSpatialExperience;
```

### Description

Determines if the Unity app's final mixed audio stream is spatialized.

At startup, the value set via the player settings is used. That initial setting can be changed dynamically at runtime via this C# property. This setting is only supported on visionOS.
