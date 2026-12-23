---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.IScriptableBakedReflectionSystem.Tick.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.IScriptableBakedReflectionSystem.Tick.html"
source_sha256: 6a096801ced5aea41f04b375718618ea47cd5cf98d311ccb3174113e6829c132
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [IScriptableBakedReflectionSystem](Experimental.Rendering.IScriptableBakedReflectionSystem.md).Tick

## Declaration

```csharp
public void Tick(Experimental.Rendering.SceneStateHash sceneStateHash,
Experimental.Rendering.IScriptableBakedReflectionSystemStageNotifier handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneStateHash | Current Scene state hash. |
| handle | A handle to receive notifications about the status of the stages of the baking process. |

### Description

This method is called every Editor update until the ScriptableBakedReflectionSystem indicates that the baking is complete, with `handle.SetIsDone(true)`. (See [IScriptableBakedReflectionSystemStageNotifier.SetIsDone](Experimental.Rendering.IScriptableBakedReflectionSystemStageNotifier.SetIsDone.md)).

You should use this to check if a bake is required by comparing the provided hashes (or your own hashes) with the baked data.  
  
If you detect any changes, then this is the place to prepare and launch baking jobs.
While the jobs are running, you can indicate their progress with the `handle.EnterStage(stage, progressMessage, progress)` call. See [IScriptableBakedReflectionSystemStageNotifier.EnterStage](Experimental.Rendering.IScriptableBakedReflectionSystemStageNotifier.EnterStage.md).  
  
See [IScriptableBakedReflectionSystem](Experimental.Rendering.IScriptableBakedReflectionSystem.md) for examples.
