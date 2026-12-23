---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorderOptions.SumAllSamplesInFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorderOptions.SumAllSamplesInFrame.html"
source_sha256: 17f764303edc9430c345731571a9edcedb3d74a9b8c10695482e7f9cc83b6089
---

# [ProfilerRecorderOptions](Unity.Profiling.ProfilerRecorderOptions.md).SumAllSamplesInFrame

## Declaration

```csharp

```

### Description

Use to sum all samples within a frame and collect those as one sample per frame.

```csharp
using System;
using Unity.Profiling;
using UnityEngine;

public class CollectGCAllocCountExample2
{
    static void PrintGCAllocCount(Action a)
    {
        using (var gcAllocRecorder = ProfilerRecorder.StartNew(ProfilerCategory.Internal, "GC.Alloc", 1, ProfilerRecorderOptions.SumAllSamplesInFrame | ProfilerRecorderOptions.CollectOnlyOnCurrentThread))
        {
            a.Invoke();

            gcAllocRecorder.Stop();

            var count = gcAllocRecorder.Count == 0 ? 0 : gcAllocRecorder.GetSample(0).Count;
            Debug.Log("GC allocs count: " + count);
        }
    }
}
```

Additional resources: [ProfilerRecorderSample](Unity.Profiling.ProfilerRecorderSample.md).
