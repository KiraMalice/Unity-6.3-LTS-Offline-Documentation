---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.AudioMixer.TransitionToSnapshots.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.AudioMixer.TransitionToSnapshots.html"
source_sha256: 6307ad63a28f8f8e7e169519a975ae22530357be68a2cc3c231e7bb6164f82c5
---

# [AudioMixer](Audio.AudioMixer.md).TransitionToSnapshots

## Declaration

```csharp
public void TransitionToSnapshots(AudioMixerSnapshot[] snapshots,
float[] weights,
float timeToReach);
```

### Parameters

| Parameter | Description |
| --- | --- |
| snapshots | The set of snapshots to be mixed. |
| weights | The mix weights for the snapshots specified. |
| timeToReach | Relative time after which the mixture should be reached from any current state. |

### Description

Transitions to a weighted mixture of the snapshots specified. This can be used for games that specify the game state as a continuum between states or for interpolating snapshots from a triangulated map location.
