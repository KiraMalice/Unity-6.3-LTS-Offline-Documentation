---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.html"
source_sha256: 1130ed2113c837d313878720f67ed4b50567b7c3626e3c96d81a1c420aa727a9
---

# PlayableExtensions

class in
UnityEngine.Playables

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Extensions for all the types that implements [IPlayable](Playables.IPlayable.md).

Extension methods are static methods that can be called as if they were instance methods on the extended type.

```csharp
using UnityEngine;
using UnityEngine.Animations;
using UnityEngine.Playables;

public class ExamplePlayableBehaviour : PlayableBehaviour
{
    void Start()
    {
        PlayableGraph graph = PlayableGraph.Create();
        AnimationMixerPlayable mixer = AnimationMixerPlayable.Create(graph, 1);

        // Calling method PlayableExtensions.SetDuration on AnimationMixerPlayable as if it was an instance method.
        mixer.SetDuration(10);

        // The line above is the same as calling directly PlayableExtensions.SetDuration, but it is more compact and readable.
        PlayableExtensions.SetDuration(mixer, 10);
    }
}
```

### Static Methods

| Method | Description |
| --- | --- |
| [AddInput](Playables.PlayableExtensions.AddInput.md) | Create a new input port and connect it to the output port of the given Playable. |
| [ConnectInput](Playables.PlayableExtensions.ConnectInput.md) | Connect the output port of a Playable to one of the input ports. |
| [Destroy](Playables.PlayableExtensions.Destroy.md) | Destroys the current Playable. |
| [DisconnectInput](Playables.PlayableExtensions.DisconnectInput.md) | Disconnect the input port of a Playable. |
| [GetDuration](Playables.PlayableExtensions.GetDuration.md) | Returns the duration of the Playable. |
| [GetGraph](Playables.PlayableExtensions.GetGraph.md) | Returns the PlayableGraph that owns this Playable. A Playable can only be used in the graph that was used to create it. |
| [GetInput](Playables.PlayableExtensions.GetInput.md) | Returns the Playable connected at the given input port index. |
| [GetInputCount](Playables.PlayableExtensions.GetInputCount.md) | Returns the number of inputs supported by the Playable. |
| [GetInputWeight](Playables.PlayableExtensions.GetInputWeight.md) | Returns the weight of the Playable connected at the given input port index. |
| [GetLeadTime](Playables.PlayableExtensions.GetLeadTime.md) | Returns the Playable lead time in seconds. |
| [GetOutput](Playables.PlayableExtensions.GetOutput.md) | Returns the Playable connected at the given output port index. |
| [GetOutputCount](Playables.PlayableExtensions.GetOutputCount.md) | Returns the number of outputs supported by the Playable. |
| [GetPlayState](Playables.PlayableExtensions.GetPlayState.md) | Returns the current PlayState of the Playable. |
| [GetPreviousTime](Playables.PlayableExtensions.GetPreviousTime.md) | Returns the previous local time of the Playable. |
| [GetPropagateSetTime](Playables.PlayableExtensions.GetPropagateSetTime.md) | Returns the time propagation behavior of this Playable. |
| [GetSpeed](Playables.PlayableExtensions.GetSpeed.md) | Returns the speed multiplier that is applied to the the current Playable. |
| [GetTime](Playables.PlayableExtensions.GetTime.md) | Returns the current local time of the Playable. |
| [GetTraversalMode](Playables.PlayableExtensions.GetTraversalMode.md) | Returns the propagation mode for the multi-output playable. |
| [IsDone](Playables.PlayableExtensions.IsDone.md) | Returns a flag indicating that a playable has completed its operation. |
| [IsNull](Playables.PlayableExtensions.IsNull.md) | Returns true if the Playable is null, false otherwise. |
| [IsValid](Playables.PlayableExtensions.IsValid.md) | Returns the vality of the current Playable. |
| [Pause](Playables.PlayableExtensions.Pause.md) | Tells to pause the Playable. |
| [Play](Playables.PlayableExtensions.Play.md) | Starts to play the Playable. |
| [SetDone](Playables.PlayableExtensions.SetDone.md) | Changes a flag indicating that a playable has completed its operation. |
| [SetDuration](Playables.PlayableExtensions.SetDuration.md) | Changes the duration of the Playable. |
| [SetInputCount](Playables.PlayableExtensions.SetInputCount.md) | Changes the number of inputs supported by the Playable. |
| [SetInputWeight](Playables.PlayableExtensions.SetInputWeight.md) | Changes the weight of the Playable connected to the current Playable. |
| [SetLeadTime](Playables.PlayableExtensions.SetLeadTime.md) | Sets the Playable lead time in seconds. |
| [SetOutputCount](Playables.PlayableExtensions.SetOutputCount.md) | Changes the number of outputs supported by the Playable. |
| [SetPropagateSetTime](Playables.PlayableExtensions.SetPropagateSetTime.md) | Changes the time propagation behavior of this Playable. |
| [SetSpeed](Playables.PlayableExtensions.SetSpeed.md) | Changes the speed multiplier that is applied to the the current Playable. |
| [SetTime](Playables.PlayableExtensions.SetTime.md) | Changes the current local time of the Playable. |
| [SetTraversalMode](Playables.PlayableExtensions.SetTraversalMode.md) | Sets the propagation mode of PrepareFrame and ProcessFrame for the multi-output playable. |
