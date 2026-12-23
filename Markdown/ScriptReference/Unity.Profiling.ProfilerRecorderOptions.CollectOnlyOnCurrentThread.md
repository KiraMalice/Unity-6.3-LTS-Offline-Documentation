---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorderOptions.CollectOnlyOnCurrentThread.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorderOptions.CollectOnlyOnCurrentThread.html"
source_sha256: 7684a0a878c377b90905a9f6648d062abbde03baba05a210c9550b1647bd2128
---

# [ProfilerRecorderOptions](Unity.Profiling.ProfilerRecorderOptions.md).CollectOnlyOnCurrentThread

## Declaration

```csharp

```

### Description

Use to collect samples only on the thread ProfilerRecorder was initialized on.

```csharp
using System;
using Unity.Profiling;
using UnityEngine;

public class CollectGCAllocCountExample
{
    static void PrintGCAllocCount(Action a)
    {
        using (var gcAllocRecorder = ProfilerRecorder.StartNew(ProfilerCategory.Internal, "GC.Alloc", 100, ProfilerRecorderOptions.CollectOnlyOnCurrentThread))
        {
            a.Invoke();

            gcAllocRecorder.Stop();

            Debug.Log("GC allocs count: " + gcAllocRecorder.Count);
        }
    }
}
```
