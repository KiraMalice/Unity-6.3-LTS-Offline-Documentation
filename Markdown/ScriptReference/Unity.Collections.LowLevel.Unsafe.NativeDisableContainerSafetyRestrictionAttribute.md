---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeDisableContainerSafetyRestrictionAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeDisableContainerSafetyRestrictionAttribute.html"
source_sha256: 56bd080c39687d87f0f53d8203aa4beeb4c83ef56915af70ee2a2d1d9acfbf89
---

# NativeDisableContainerSafetyRestrictionAttribute

class in
Unity.Collections.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Explicitly disable the safety system for a NativeContainer.

By default, the safety system tracks native containers to avoid race conditions. The safety system catches many race condition bugs, but
sometimes you might need to use job and data access that doesn't fit into the safety system. This attribute lets you explicitly disable the safety system for a
specific NativeContainer and gives you full control. However, if for example you call `Dispose` on a NativeArray while a job is running, the safety system
can't give you any error messages and Unity will most likely crash in that situation.

```csharp
using Unity.Collections;
using Unity.Collections.LowLevel.Unsafe;
using Unity.Jobs;

struct MyJob : IJob
{
    [NativeDisableContainerSafetyRestriction]
    NativeArray<int> unsafeArrayAccess;

    public void Execute()
    {
        //...
    }
}
```
