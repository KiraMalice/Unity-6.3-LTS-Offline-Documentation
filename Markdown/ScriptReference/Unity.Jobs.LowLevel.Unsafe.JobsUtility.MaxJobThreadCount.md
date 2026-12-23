---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.MaxJobThreadCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.MaxJobThreadCount.html"
source_sha256: a2a0d9813ad1392376e7cb9d27360b0778f45b19fd056e5c9644e01b6fbe93c0
---

# [JobsUtility](Unity.Jobs.LowLevel.Unsafe.JobsUtility.md).MaxJobThreadCount

## Declaration

```csharp
public static int MaxJobThreadCount;
```

### Description

The maximum number of job threads that the job system can create.

This maximum is the maximum number of threads that the job can system support. However, the maximum number of job worker threads that the job system
creates is lower because the job system doesn't create more job worker threads than logical CPU cores on the target hardware. This value is useful for compile time constants,
however when used for creating buffers it might be larger than what you need. If you want to allocate a buffer that can be subdivided evenly between job worker threads, use
the runtime constant that [JobsUtility.ThreadIndexCount](Unity.Jobs.LowLevel.Unsafe.JobsUtility.ThreadIndexCount.md) returns.
SA: Unity.Jobs.LowLevel.Unsafe.JobsUtility.ThreadIndexCount

```csharp
using UnityEngine;

public class JobWorkerExample : MonoBehaviour
{
    void Update()
    {
        // Sets worker count thread to 1
        Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobWorkerCount = 1;
        // Sets worker count thread to 4
        Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobWorkerCount = 4;
        // Reads the value of JobWorkerCount and outputs it to the Unity log
        Debug.Log("${ Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobWorkerCount}");

    }
}
```
