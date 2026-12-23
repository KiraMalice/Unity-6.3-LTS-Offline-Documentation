---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobWorkerMaximumCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobWorkerMaximumCount.html"
source_sha256: a7763b85cdb553c1e1caa6b3ce83b010c054497cb6fef0627c74f910ab84eb0b
---

# [JobsUtility](Unity.Jobs.LowLevel.Unsafe.JobsUtility.md).JobWorkerMaximumCount

## Declaration

```csharp
public static int JobWorkerMaximumCount;
```

### Description

Maximum number of worker threads available to the Unity JobQueue (Read Only).

This property determines the maximum number of worker threads when you set the [JobWorkerCount](Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobWorkerCount.md) property. This value is read-only at runtime, but you can set it with the command line argument `-job-worker-count value` for the Editor or standalone Players.
Unity ignores this setting if this value exceeds the default value that the runtime selects for the specific platform and hardware.
