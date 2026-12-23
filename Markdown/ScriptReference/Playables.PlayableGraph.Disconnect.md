---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableGraph.Disconnect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableGraph.Disconnect.html"
source_sha256: 49b18f867fc08372ec83f068e38ccfce0872f12ce92c17df1851ac146b3f0ada
---

# [PlayableGraph](Playables.PlayableGraph.md).Disconnect

## Declaration

```csharp
public void Disconnect(U input,
int inputPort);
```

### Parameters

| Parameter | Description |
| --- | --- |
| input | The source playabe or its handle. |
| inputPort | The port used in the source playable. |

### Description

Disconnects the [Playable](Playables.Playable.md). The connections determine the topology of the [PlayableGraph](Playables.PlayableGraph.md) and how it is evaluated.
