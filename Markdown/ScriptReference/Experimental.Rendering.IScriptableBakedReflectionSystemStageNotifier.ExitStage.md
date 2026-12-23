---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.IScriptableBakedReflectionSystemStageNotifier.ExitStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.IScriptableBakedReflectionSystemStageNotifier.ExitStage.html"
source_sha256: 1bc78f80e2503f41e68e11ba1cb73481628c45a6eeae2238c94529611c7044db
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [IScriptableBakedReflectionSystemStageNotifier](Experimental.Rendering.IScriptableBakedReflectionSystemStageNotifier.md).ExitStage

## Declaration

```csharp
public void ExitStage(int stage);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stage | The completed stage. |

### Description

Indicates that a stage is complete.

Call this method during the ticking of an ScriptableBakedReflectionSystem. See [IScriptableBakedReflectionSystem.Tick](Experimental.Rendering.IScriptableBakedReflectionSystem.Tick.md).
