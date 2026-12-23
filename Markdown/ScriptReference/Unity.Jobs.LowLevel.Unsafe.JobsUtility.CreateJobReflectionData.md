---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.CreateJobReflectionData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.CreateJobReflectionData.html"
source_sha256: 3c2d61fa33533133cb8b98dc366cc51e08621cc0e823462dcc117be3058ee217
---

# [JobsUtility](Unity.Jobs.LowLevel.Unsafe.JobsUtility.md).CreateJobReflectionData

## Declaration

```csharp
public static IntPtr CreateJobReflectionData(Type type,
object managedJobFunction0,
object managedJobFunction1,
object managedJobFunction2);
```

## Declaration

```csharp
public static IntPtr CreateJobReflectionData(Type wrapperJobType,
Type userJobType,
object managedJobFunction0);
```

### Returns

**IntPtr**
Returns a pointer to internal JobReflectionData.

### Description

Creates job reflection data.
