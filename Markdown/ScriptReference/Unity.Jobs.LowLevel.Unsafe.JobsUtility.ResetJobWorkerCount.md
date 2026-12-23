---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.ResetJobWorkerCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.ResetJobWorkerCount.html"
source_sha256: 59f58a7073eb6f240ff757b099521b1770f83c424bca8d34e1e16a942f2c337a
---

# [JobsUtility](Unity.Jobs.LowLevel.Unsafe.JobsUtility.md).ResetJobWorkerCount

## Declaration

```csharp
public static void ResetJobWorkerCount();
```

### Description

Reset JobWorkerCount to the Unity adjusted value.

Sets JobWorkerCount to the Unity adjusted value. By default, this is JobWorkerMaximumCount. Also re-enables the Unity automatic adjustment
mode for JobWorkerCount.
