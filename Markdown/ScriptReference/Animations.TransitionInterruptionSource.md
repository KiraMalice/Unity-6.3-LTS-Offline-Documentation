---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.TransitionInterruptionSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.TransitionInterruptionSource.html"
source_sha256: 4ef3271d64c8b06f1139e49688af8721f43f26a24268b79a12b7a3c54b0201a6
---

# TransitionInterruptionSource

enumeration

## Declaration

```csharp

```

### Description

Which AnimatorState transitions can interrupt the Transition.

### Properties

| Property | Description |
| --- | --- |
| [None](Animations.TransitionInterruptionSource.None.md) | The Transition cannot be interrupted. Formely know as Atomic. |
| [Source](Animations.TransitionInterruptionSource.Source.md) | The Transition can be interrupted by transitions in the source AnimatorState. |
| [Destination](Animations.TransitionInterruptionSource.Destination.md) | The Transition can be interrupted by transitions in the destination AnimatorState. |
| [SourceThenDestination](Animations.TransitionInterruptionSource.SourceThenDestination.md) | The Transition can be interrupted by transitions in the source or the destination AnimatorState. |
| [DestinationThenSource](Animations.TransitionInterruptionSource.DestinationThenSource.md) | The Transition can be interrupted by transitions in the source or the destination AnimatorState. |
