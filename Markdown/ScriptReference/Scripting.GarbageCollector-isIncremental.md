---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Scripting.GarbageCollector-isIncremental.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Scripting.GarbageCollector-isIncremental.html"
source_sha256: 94b101bfc46ad8bef1acba7bea50db6a5042eb67e2a82f64eb9cfc1e3c7927f2
---

# [GarbageCollector](Scripting.GarbageCollector.md).isIncremental

## Declaration

```csharp
public static bool isIncremental;
```

### Description

Reports whether incremental garbage collection is enabled.

`IsIncremental` is true if incremental garbage collection is enabled in the project [PlayerSettings](PlayerSettings.md) and supported on the currently running platform. The value is false otherwise.  
  
Set the target length of an incremental collection step with [incrementalTimeSliceNanoseconds](Scripting.GarbageCollector-incrementalTimeSliceNanoseconds.md). Manually trigger an incremental garbage collection step with [CollectIncremental](Scripting.GarbageCollector.CollectIncremental.md).  
  
Additional resources: [PlayerSettings.gcIncremental](PlayerSettings-gcIncremental.md).
