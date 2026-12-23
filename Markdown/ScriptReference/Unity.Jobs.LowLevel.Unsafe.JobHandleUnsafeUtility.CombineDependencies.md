---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobHandleUnsafeUtility.CombineDependencies.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobHandleUnsafeUtility.CombineDependencies.html"
source_sha256: 6336942eeb36b8ba36b6451afac5a5823f944f48eafca767721c0ff6fcde2205
---

# [JobHandleUnsafeUtility](Unity.Jobs.LowLevel.Unsafe.JobHandleUnsafeUtility.md).CombineDependencies

## Declaration

```csharp
public static Unity.Jobs.JobHandle CombineDependencies(JobHandle* jobs,
int count);
```

### Description

Combines multiple dependencies into a single one using an unsafe array of job handles.

Additional resources: [JobHandle.CombineDependencies](Unity.Jobs.JobHandle.CombineDependencies.md).
