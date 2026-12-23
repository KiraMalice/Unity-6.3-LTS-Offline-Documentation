---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeSetClassTypeToNullOnScheduleAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeSetClassTypeToNullOnScheduleAttribute.html"
source_sha256: 864acfb82e99bf747ba9e9afb4ed36ec08b5e633a6b483d32d57a165eff62d1a
---

# NativeSetClassTypeToNullOnScheduleAttribute

class in
Unity.Collections.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Sets the managed reference to a class to null on a copy of the job struct that is passed to a job.

The job system doesn't allow managed references in a job struct. However, sometimes it's necessary to have a class in a job struct,
even though in the context of the job it is always null. When this attribute is applied to a field in a job struct, the managed reference to the class is set
to null on the copy of the job struct that's passed to the job.   
  
Additional resources: [IJob](Unity.Jobs.IJob.md).
