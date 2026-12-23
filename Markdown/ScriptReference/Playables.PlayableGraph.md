---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableGraph.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableGraph.html"
source_sha256: 788a2500c8c02305a7eb4b9576ea7d8e82be9d7e9d93ff68e04db3e6aaa86b96
---

# PlayableGraph

struct in
UnityEngine.Playables

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Use the PlayableGraph to manage [Playable](Playables.Playable.md) creations and destructions.

The PlayableGraph is also the link to different systems, through structs that implement [IPlayableOutput](Playables.IPlayableOutput.md). For example, [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md) or [AudioPlayableOutput](Audio.AudioPlayableOutput.md).

### Public Methods

| Method | Description |
| --- | --- |
| [Connect](Playables.PlayableGraph.Connect.md) | Connects two Playable instances. |
| [Destroy](Playables.PlayableGraph.Destroy.md) | Destroys the graph. |
| [DestroyOutput](Playables.PlayableGraph.DestroyOutput.md) | Destroys the PlayableOutput. |
| [DestroyPlayable](Playables.PlayableGraph.DestroyPlayable.md) | Destroys the Playable. |
| [DestroySubgraph](Playables.PlayableGraph.DestroySubgraph.md) | Destroys the Playable and all its inputs, recursively. |
| [Disconnect](Playables.PlayableGraph.Disconnect.md) | Disconnects the Playable. The connections determine the topology of the PlayableGraph and how it is evaluated. |
| [Evaluate](Playables.PlayableGraph.Evaluate.md) | Evaluates all the PlayableOutputs in the graph, and updates all the connected Playables in the graph. |
| [GetEditorName](Playables.PlayableGraph.GetEditorName.md) | Returns the name of the PlayableGraph. |
| [GetOutput](Playables.PlayableGraph.GetOutput.md) | Get PlayableOutput at the given index in the graph. |
| [GetOutputByType](Playables.PlayableGraph.GetOutputByType.md) | Get PlayableOutput of the requested type at the given index in the graph. |
| [GetOutputCount](Playables.PlayableGraph.GetOutputCount.md) | Returns the number of PlayableOutput in the graph. |
| [GetOutputCountByType](Playables.PlayableGraph.GetOutputCountByType.md) | Get the number of PlayableOutput of the requested type in the graph. |
| [GetPlayableCount](Playables.PlayableGraph.GetPlayableCount.md) | Returns the number of Playable owned by the Graph. |
| [GetResolver](Playables.PlayableGraph.GetResolver.md) | Returns the table used by the graph to resolve ExposedReferences. |
| [GetRootPlayable](Playables.PlayableGraph.GetRootPlayable.md) | Returns the Playable with no output connections at the given index. |
| [GetRootPlayableCount](Playables.PlayableGraph.GetRootPlayableCount.md) | Returns the number of Playable owned by the Graph that have no connected outputs. |
| [GetTimeUpdateMode](Playables.PlayableGraph.GetTimeUpdateMode.md) | Returns how time is incremented when playing back. |
| [IsDone](Playables.PlayableGraph.IsDone.md) | Indicates that a graph has completed its operations. |
| [IsPlaying](Playables.PlayableGraph.IsPlaying.md) | Indicates that a graph is presently running. |
| [IsValid](Playables.PlayableGraph.IsValid.md) | Returns true if the PlayableGraph has been properly constructed using PlayableGraph.CreateGraph and is not deleted. |
| [Play](Playables.PlayableGraph.Play.md) | Plays the graph. |
| [SetResolver](Playables.PlayableGraph.SetResolver.md) | Changes the table used by the graph to resolve ExposedReferences. |
| [SetTimeUpdateMode](Playables.PlayableGraph.SetTimeUpdateMode.md) | Changes how time is incremented when playing back. |
| [Stop](Playables.PlayableGraph.Stop.md) | Stops the graph, if it is playing. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](Playables.PlayableGraph.Create.md) | Creates a PlayableGraph. |
