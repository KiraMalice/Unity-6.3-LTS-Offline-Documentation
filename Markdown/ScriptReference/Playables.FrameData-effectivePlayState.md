---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.FrameData-effectivePlayState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.FrameData-effectivePlayState.html"
source_sha256: c903a6a8ea2addd31773f3f4d4597fb67adb5dccd8b508deb9f3736ae359113a
---

# [FrameData](Playables.FrameData.md).effectivePlayState

## Declaration

```csharp
public Playables.PlayState effectivePlayState;
```

### Description

The accumulated play state of this playable.

The effective play state is the accumulated play state of the playable and its ancestors. For example, a playable can be set to the Playing play state, but if its parent is Paused, then its effective play state is Paused.
