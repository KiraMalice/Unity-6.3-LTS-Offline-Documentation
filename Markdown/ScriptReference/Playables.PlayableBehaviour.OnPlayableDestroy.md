---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableBehaviour.OnPlayableDestroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableBehaviour.OnPlayableDestroy.html"
source_sha256: 2af26245d898cac4b563df89fec6d60cc6ed44a54d431d7c67bf61ca0329b0b9
---

# [PlayableBehaviour](Playables.PlayableBehaviour.md).OnPlayableDestroy

## Declaration

```csharp
public void OnPlayableDestroy(Playables.Playable playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) that owns the current PlayableBehaviour. |

### Description

This function is called when the [Playable](Playables.Playable.md) that owns the PlayableBehaviour is destroyed.

The playable can be destroyed with [PlayableExtensions.Destroy](Playables.PlayableExtensions.Destroy.md).
