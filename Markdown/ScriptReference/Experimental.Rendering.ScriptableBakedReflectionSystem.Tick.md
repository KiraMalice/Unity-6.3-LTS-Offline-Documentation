---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.ScriptableBakedReflectionSystem.Tick.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.ScriptableBakedReflectionSystem.Tick.html"
source_sha256: 9a1b128e5fe8dd86eb5337a4e1d8ce82805a071f521049f39055d982d45982fe
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ScriptableBakedReflectionSystem](Experimental.Rendering.ScriptableBakedReflectionSystem.md).Tick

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

This method is called during the Editor update until the ScriptableBakedReflectionSystem indicates that the baking is complete, with `handle.SetIsDone(true)`. (See [IScriptableBakedReflectionSystemStageNotifier.SetIsDone](Experimental.Rendering.IScriptableBakedReflectionSystemStageNotifier.SetIsDone.md)).

This implementation does nothing.  
  
Override this method in your own implementation to prepare and issue baking jobs if required in your ScriptableBakedReflectionSystem. See [IScriptableBakedReflectionSystem](Experimental.Rendering.IScriptableBakedReflectionSystem.md).
