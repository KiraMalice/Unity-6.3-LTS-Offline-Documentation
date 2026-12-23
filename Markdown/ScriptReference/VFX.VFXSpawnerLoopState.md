---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXSpawnerLoopState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXSpawnerLoopState.html"
source_sha256: 13cf853158a9ce54c6c8d601b06b12367b5b81a3f4cb483906058c0324370167
---

# VFXSpawnerLoopState

enumeration

## Declaration

```csharp

```

### Description

This enum describes the state of VFXSpawner.

### Properties

| Property | Description |
| --- | --- |
| [Finished](VFX.VFXSpawnerLoopState.Finished.md) | If the VFXSpawner is in this state then it has finished and is currently awaiting a Play invocation. This is the default and final state. |
| [DelayingBeforeLoop](VFX.VFXSpawnerLoopState.DelayingBeforeLoop.md) | If the VFXSpawner is in this state, then it is waiting before it starts a loop. |
| [Looping](VFX.VFXSpawnerLoopState.Looping.md) | If the VFXSpawner is in this state, then it is currently looping. When in this state, VFXSpawnerState.playing is true. |
| [DelayingAfterLoop](VFX.VFXSpawnerLoopState.DelayingAfterLoop.md) | If the VFXSpawner is in this state, then it is waiting after a loop has reached the end. |
