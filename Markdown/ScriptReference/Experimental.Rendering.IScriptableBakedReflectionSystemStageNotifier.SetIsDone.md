---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.IScriptableBakedReflectionSystemStageNotifier.SetIsDone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.IScriptableBakedReflectionSystemStageNotifier.SetIsDone.html"
source_sha256: c47e8dc20a3551467fd6cab46f2f4fe478f4162e3570eb30662432a12d7cdc7b
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [IScriptableBakedReflectionSystemStageNotifier](Experimental.Rendering.IScriptableBakedReflectionSystemStageNotifier.md).SetIsDone

## Declaration

```csharp
public void SetIsDone(bool isDone);
```

### Parameters

| Parameter | Description |
| --- | --- |
| isDone | Whether the baking is complete. |

### Description

Indicates whether the baking is complete.

Call this method during the ticking of an ScriptableBakedReflectionSystem. See [IScriptableBakedReflectionSystem.Tick](Experimental.Rendering.IScriptableBakedReflectionSystem.Tick.md).
