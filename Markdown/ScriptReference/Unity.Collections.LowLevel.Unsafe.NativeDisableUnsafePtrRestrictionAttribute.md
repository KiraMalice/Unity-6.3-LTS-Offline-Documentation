---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeDisableUnsafePtrRestrictionAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeDisableUnsafePtrRestrictionAttribute.html"
source_sha256: 8e583112a4c9133724c884ce190c59430c119a78b9599f8756daecc3172062f8
---

# NativeDisableUnsafePtrRestrictionAttribute

class in
Unity.Collections.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Enable the use of unsafe pointers in jobs.

By default, unsafe pointers aren't allowed in jobs because it isn't possible for the Job Debugger to gurantee race condition free
behavior. This attribute lets you explicitly disable the restriction on a job.

```csharp
struct MyJob : IJob
{
    [NativeDisableUnsafePtrRestriction]
    int* myCustomPointer;


    void Execute()
    {
        ...
    }
}
```
