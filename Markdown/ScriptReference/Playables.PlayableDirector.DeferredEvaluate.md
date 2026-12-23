---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableDirector.DeferredEvaluate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableDirector.DeferredEvaluate.html"
source_sha256: 8a062a5116cb476e5336289b8685ffdcfdab0323c45d8f4903061f36bedcb352
---

# [PlayableDirector](Playables.PlayableDirector.md).DeferredEvaluate

## Declaration

```csharp
public void DeferredEvaluate();
```

### Description

Schedules the [PlayableDirector](Playables.PlayableDirector.md) to perform [PlayableGraph.Evaluate](Playables.PlayableGraph.Evaluate.md) on the [PlayableGraph](Playables.PlayableGraph.md) associated with the [PlayableDirector.playableAsset](Playables.PlayableDirector-playableAsset.md) on the next update.

This only has an effect in the Editor when not in Play Mode.
