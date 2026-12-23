---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.ScriptableBakedReflectionSystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.ScriptableBakedReflectionSystem.html"
source_sha256: 8190ad354e4d775450168c56749092a4c543fe53b79ed29e3a864838487ed007
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# ScriptableBakedReflectionSystem

class in
UnityEditor.Experimental.Rendering

  

Implements interfaces:[IScriptableBakedReflectionSystem](Experimental.Rendering.IScriptableBakedReflectionSystem.md)

## Declaration

```csharp

```

### Description

Empty implementation of [IScriptableBakedReflectionSystem](Experimental.Rendering.IScriptableBakedReflectionSystem.md).

Use this class as a base class and override its methods to implement your own ScriptableBakedReflectionSystem.

### Properties

| Property | Description |
| --- | --- |
| [stageCount](Experimental.Rendering.ScriptableBakedReflectionSystem-stageCount.md) | Number of stages of the baking process. |
| [stateHashes](Experimental.Rendering.ScriptableBakedReflectionSystem-stateHashes.md) | The hashes of the current baked state of the ScriptableBakedReflectionSystem. |

### Public Methods

| Method | Description |
| --- | --- |
| [BakeAllReflectionProbes](Experimental.Rendering.ScriptableBakedReflectionSystem.BakeAllReflectionProbes.md) | Implement this method to bake all of the loaded reflection probes. |
| [Cancel](Experimental.Rendering.ScriptableBakedReflectionSystem.Cancel.md) | Cancel the running bake jobs. |
| [Clear](Experimental.Rendering.ScriptableBakedReflectionSystem.Clear.md) | Clear the state of ScriptableBakedReflectionSystem. |
| [SynchronizeReflectionProbes](Experimental.Rendering.ScriptableBakedReflectionSystem.SynchronizeReflectionProbes.md) | Synchronize the baked data with the actual components and rendering settings. |
| [Tick](Experimental.Rendering.ScriptableBakedReflectionSystem.Tick.md) | This method is called during the Editor update until the ScriptableBakedReflectionSystem indicates that the baking is complete, with handle.SetIsDone(true). (See IScriptableBakedReflectionSystemStageNotifier.SetIsDone). |
