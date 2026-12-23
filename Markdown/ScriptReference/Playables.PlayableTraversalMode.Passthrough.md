---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableTraversalMode.Passthrough.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableTraversalMode.Passthrough.html"
source_sha256: 11a7b8442f4dd9796a59f01dbfaf238c092d7244d9e8cfc82c19658f38e7a92b
---

# [PlayableTraversalMode](Playables.PlayableTraversalMode.md).Passthrough

## Declaration

```csharp

```

### Description

Causes the [Playable](Playables.Playable.md) to act as a passthrough for PrepareFrame and ProcessFrame. If the [PlayableOutput](Playables.PlayableOutput.md) being processed is connected to the n-th input port of the [Playable](Playables.Playable.md), the [Playable](Playables.Playable.md) only propagates the n-th output port. Use this enum value in conjunction with [PlayableOutput](Playables.PlayableOutput.md) SetSourceOutputPort.
