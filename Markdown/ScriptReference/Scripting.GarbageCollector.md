---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Scripting.GarbageCollector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Scripting.GarbageCollector.html"
source_sha256: 3003cd9b9c6b9e3502105583b11bebf8bf40b273bc3798576279044b366dc537
---

# GarbageCollector

class in
UnityEngine.Scripting

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

API to control the garbage collector on the Mono and IL2CPP scripting backends.

See [GarbageCollector.GCMode](Scripting.GarbageCollector.GCMode.md) for how to change the global garbage collector operation mode.

### Static Properties

| Property | Description |
| --- | --- |
| [GCMode](Scripting.GarbageCollector.GCMode.md) | Set and get global garbage collector operation mode. |
| [incrementalTimeSliceNanoseconds](Scripting.GarbageCollector-incrementalTimeSliceNanoseconds.md) | The target duration of a collection step when performing incremental garbage collection. |
| [isIncremental](Scripting.GarbageCollector-isIncremental.md) | Reports whether incremental garbage collection is enabled. |

### Static Methods

| Method | Description |
| --- | --- |
| [CollectIncremental](Scripting.GarbageCollector.CollectIncremental.md) | Perform an on-demand incremental garbage collection for a maximum duration specified by the nanoseconds parameter. |

### Events

| Event | Description |
| --- | --- |
| [GCModeChanged](Scripting.GarbageCollector.GCModeChanged.md) | Subscribe to this event to get notified when GarbageCollector.GCMode changes. |
