---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableGraph.DestroyPlayable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableGraph.DestroyPlayable.html"
source_sha256: ca8aa55757119bd326ba01730b701a2869f451c0bf4eb811ba6944c7c431c399
---

# [PlayableGraph](Playables.PlayableGraph.md).DestroyPlayable

## Declaration

```csharp
public void DestroyPlayable(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The playable to destroy. |

### Description

Destroys the Playable.

Playables connected to the destroyed Playable output ports are orphaned. These orphaned Playables still exist in the PlayableGraph. Orphaned Playables are not updated until they are connected to a branch that is connected to a [PlayableOutput](Playables.PlayableOutput.md).
