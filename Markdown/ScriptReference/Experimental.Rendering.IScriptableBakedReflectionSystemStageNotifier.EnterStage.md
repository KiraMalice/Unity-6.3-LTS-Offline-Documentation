---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.IScriptableBakedReflectionSystemStageNotifier.EnterStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.IScriptableBakedReflectionSystemStageNotifier.EnterStage.html"
source_sha256: e83e9e9db9c41e0defa86208a10b55d76c43fb91c9976fd4d7737ae18f974883
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [IScriptableBakedReflectionSystemStageNotifier](Experimental.Rendering.IScriptableBakedReflectionSystemStageNotifier.md).EnterStage

## Declaration

```csharp
public void EnterStage(int stage,
string progressMessage,
float progress);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stage | The current stage in progress. |
| progressMessage | The progress message to display. |
| progress | The progress to report (between 0 and 1). |

### Description

Update the baking stage progress information.

Call this method during the ticking of an ScriptableBakedReflectionSystem. (See [IScriptableBakedReflectionSystem.Tick](Experimental.Rendering.IScriptableBakedReflectionSystem.Tick.md)).  
  
The progress will be reported in the status bar in the bottom left of the editor window.
