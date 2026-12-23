---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSettings.Mobile-muteState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSettings.Mobile-muteState.html"
source_sha256: 4f5352c795583055ec635aee1aceedba32ea339f51edad84eda81660f8bd911c
---

# [AudioSettings.Mobile](AudioSettings.Mobile.md).muteState

[Switch to Manual](../Manual/class-AudioSettings.md "Go to AudioSettings Component in the Manual")

## Declaration

```csharp
public static bool muteState;
```

### Description

Returns true if current device media volume is 0.

**Note**: On iOS mute switch state is not detected because there is no native iOS API to detect if the mute switch is enabled/disabled.
