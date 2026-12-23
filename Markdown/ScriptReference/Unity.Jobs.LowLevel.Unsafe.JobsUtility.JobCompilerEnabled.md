---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobCompilerEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobCompilerEnabled.html"
source_sha256: 1a8dd8209734751ff3420b6d007af9daf595b9a561c3e2b1a0120bea91b1e04a
---

# [JobsUtility](Unity.Jobs.LowLevel.Unsafe.JobsUtility.md).JobCompilerEnabled

## Declaration

```csharp
public static bool JobCompilerEnabled;
```

### Description

Set whether to run jobs in Mono or Burst.

When disabled, this forces jobs that have already been compiled with Burst to run in Mono instead. For example, if you want to debug jobs
or want to compare behavior or performance.
