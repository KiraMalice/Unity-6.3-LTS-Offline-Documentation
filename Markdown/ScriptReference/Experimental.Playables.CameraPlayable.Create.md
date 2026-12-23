---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Playables.CameraPlayable.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Playables.CameraPlayable.Create.html"
source_sha256: 99738355b84f9efd02d97c855207eeb51b788133e378b39495937fa0c65c9e68
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [CameraPlayable](Experimental.Playables.CameraPlayable.md).Create

## Declaration

```csharp
public static Experimental.Playables.CameraPlayable Create(Playables.PlayableGraph graph,
Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The [PlayableGraph](Playables.PlayableGraph.md) object that will own the [CameraPlayable](Experimental.Playables.CameraPlayable.md). |
| camera | [Camera](Camera.md) used to produce a texture in the [PlayableGraph](Playables.PlayableGraph.md). |

### Returns

**CameraPlayable**
A [CameraPlayable](Experimental.Playables.CameraPlayable.md) linked to the [PlayableGraph](Playables.PlayableGraph.md).

### Description

Creates a [CameraPlayable](Experimental.Playables.CameraPlayable.md) in the [PlayableGraph](Playables.PlayableGraph.md).
