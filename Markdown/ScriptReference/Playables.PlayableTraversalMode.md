---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableTraversalMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableTraversalMode.html"
source_sha256: 63a002a4b8691030eee90ffe6f4dccb43f38d556fe55a5316801f5cd67f7a168
---

# PlayableTraversalMode

enumeration

## Declaration

```csharp

```

### Description

Traversal mode for [Playable](Playables.Playable.md)s.

### Properties

| Property | Description |
| --- | --- |
| [Mix](Playables.PlayableTraversalMode.Mix.md) | Causes the Playable to prepare and process it's inputs when demanded by an output. |
| [Passthrough](Playables.PlayableTraversalMode.Passthrough.md) | Causes the Playable to act as a passthrough for PrepareFrame and ProcessFrame. If the PlayableOutput being processed is connected to the n-th input port of the Playable, the Playable only propagates the n-th output port. Use this enum value in conjunction with PlayableOutput SetSourceOutputPort. |
