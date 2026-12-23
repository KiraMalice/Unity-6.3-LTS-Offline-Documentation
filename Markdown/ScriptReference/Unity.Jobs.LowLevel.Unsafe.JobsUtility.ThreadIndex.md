---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.ThreadIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.ThreadIndex.html"
source_sha256: d0a3ec7dc43fd2c4fb2e1fc9fad16d6f2a397f8c28e78f7bb69178241df3b06c
---

# [JobsUtility](Unity.Jobs.LowLevel.Unsafe.JobsUtility.md).ThreadIndex

## Declaration

```csharp
public static int ThreadIndex;
```

### Description

Gets the index for the current thread when executing a job, otherwise 0.

When multiple threads are executing jobs, no two threads have the same index. The range of this property is `[0, Unity.Jobs.LowLevel.Unsafe.JobsUtility.ThreadIndexCount)`.
The value returned when used from within a job is the same as the value stored in job members decorated with `[Unity.Collections.LowLevel.Unsafe.NativeSetThreadIndexAttribute]`.
SA: Unity.Jobs.LowLevel.Unsafe.JobsUtility.ThreadIndexCount
