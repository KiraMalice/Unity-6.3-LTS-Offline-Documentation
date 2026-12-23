---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-audioSpatialExperience.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-audioSpatialExperience.html"
source_sha256: baab17bb82520e76d9068b0deb35abf2557deb92f748382f8f758c39db6deae4
---

# [PlayerSettings](PlayerSettings.md).audioSpatialExperience

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static AudioSpatialExperience audioSpatialExperience;
```

### Description

Determines if the Unity app's final mixed audio stream is spatialized.

The value selected here is set once when the app is first started. This value can be changed dynamically at runtime via the C# [AudioSettings.audioSpatialExperience](AudioSettings-audioSpatialExperience.md) property. This setting is only supported on visionOS.
