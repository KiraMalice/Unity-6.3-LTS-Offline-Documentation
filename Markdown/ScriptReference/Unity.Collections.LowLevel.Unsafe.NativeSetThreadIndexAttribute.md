---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeSetThreadIndexAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeSetThreadIndexAttribute.html"
source_sha256: 76db287c1500df9b756d51380da5a2da0a10ed9fa9d4272c9c4a5d11b72e5a46
---

# NativeSetThreadIndexAttribute

class in
Unity.Collections.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Inject a worker thread index into an int on the job struct.

This is usually used in the implementation of atomic containers. The index is guaranteed to be unique to any other job that might
be running in parallel.  
  
Additional resources: [JobsUtility.ThreadIndex](Unity.Jobs.LowLevel.Unsafe.JobsUtility.ThreadIndex.md)
