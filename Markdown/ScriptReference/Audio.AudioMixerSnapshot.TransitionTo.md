---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.AudioMixerSnapshot.TransitionTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.AudioMixerSnapshot.TransitionTo.html"
source_sha256: 933e9e2a1d8ff4a862ca7133d878d1f05f71bda847d73a2a897a9c7234724f82
---

# [AudioMixerSnapshot](Audio.AudioMixerSnapshot.md).TransitionTo

## Declaration

```csharp
public void TransitionTo(float timeToReach);
```

### Parameters

| Parameter | Description |
| --- | --- |
| timeToReach | Relative time after which this snapshot should be reached from any current state. |

### Description

Performs an interpolated transition towards this snapshot over the time interval specified.
