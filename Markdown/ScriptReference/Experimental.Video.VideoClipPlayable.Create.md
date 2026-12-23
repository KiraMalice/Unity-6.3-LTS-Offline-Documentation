---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Video.VideoClipPlayable.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Video.VideoClipPlayable.Create.html"
source_sha256: 9d4005faf4cdee5c132040608d2750a6a37a83f334032f85d5e035984f4d0fa6
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [VideoClipPlayable](Experimental.Video.VideoClipPlayable.md).Create

## Declaration

```csharp
public static Experimental.Video.VideoClipPlayable Create(Playables.PlayableGraph graph,
Video.VideoClip clip,
bool looping);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The [PlayableGraph](Playables.PlayableGraph.md) object that will own the [VideoClipPlayable](Experimental.Video.VideoClipPlayable.md). |
| looping | Indicates if [VideoClip](Video.VideoClip.md) loops when it reaches the end. |
| clip | [VideoClip](Video.VideoClip.md) used to produce textures in the [PlayableGraph](Playables.PlayableGraph.md). |

### Returns

**VideoClipPlayable**
A [VideoClipPlayable](Experimental.Video.VideoClipPlayable.md) linked to the [PlayableGraph](Playables.PlayableGraph.md).

### Description

Creates a [VideoClipPlayable](Experimental.Video.VideoClipPlayable.md) in the [PlayableGraph](Playables.PlayableGraph.md).
