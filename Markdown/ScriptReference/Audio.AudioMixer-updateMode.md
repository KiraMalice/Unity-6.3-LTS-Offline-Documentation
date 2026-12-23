---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.AudioMixer-updateMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.AudioMixer-updateMode.html"
source_sha256: 4a0b86d6001aac018a0c5d16bdaaece89a4cf09be2e0d6e0e01483ce4ec55968
---

# [AudioMixer](Audio.AudioMixer.md).updateMode

## Declaration

```csharp
public Audio.AudioMixerUpdateMode updateMode;
```

### Description

How time should progress for this AudioMixer. Used during Snapshot transitions.

During update of AudioMixers and Snapshot transitions, this property defines how those transitions should progress.

- AudioMixerUpdateMode.Normal updates the AudioMixer with scaled game time progression.
- AudioMixerUpdateMode.UnscaledTime ignores [Time.timeScale](Time-timeScale.md) changes and updates the AudioMixer in realtime.
