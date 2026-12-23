---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSettings.Mobile-stopAudioOutputOnMute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSettings.Mobile-stopAudioOutputOnMute.html"
source_sha256: 211eda81592c4db28f1f93ea9b5a47810a20fda293e4f81e3b8c4acff929223b
---

# [AudioSettings.Mobile](AudioSettings.Mobile.md).stopAudioOutputOnMute

[Switch to Manual](../Manual/class-AudioSettings.md "Go to AudioSettings Component in the Manual")

## Declaration

```csharp
public static bool stopAudioOutputOnMute;
```

### Description

Set this property to true to make audio output thread automatically stop when device media volume is set to 0 and to start it again when volume is not 0.

Default value is false.  
  
**Note**: Setting this property to true when device media volume is 0 stops audio output thread. Setting it to false when audio output thread is stopped starts this thread.
