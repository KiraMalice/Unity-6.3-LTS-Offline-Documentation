---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.ScriptPlayableOutput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.ScriptPlayableOutput.html"
source_sha256: 25143778b7dcd0fcd3de894f667a8964c6eb298ac41d3f49e44a95fcbaaf6b58
---

# ScriptPlayableOutput

struct in
UnityEngine.Playables

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

  

Implements interfaces:[IPlayableOutput](Playables.IPlayableOutput.md)

## Declaration

```csharp

```

### Description

A [IPlayableOutput](Playables.IPlayableOutput.md) implementation that contains a script output for the a [PlayableGraph](Playables.PlayableGraph.md).

A branch of a [PlayableGraph](Playables.PlayableGraph.md) must be connected to an output to be evaluated.

NOTE: You can use [PlayableOutputExtensions](Playables.PlayableOutputExtensions.md) methods with ScriptPlayableOutput objects.

### Static Properties

| Property | Description |
| --- | --- |
| [Null](Playables.ScriptPlayableOutput.Null.md) | Returns an invalid ScriptPlayableOutput. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](Playables.ScriptPlayableOutput.Create.md) | Creates a new ScriptPlayableOutput in the associated PlayableGraph. |
