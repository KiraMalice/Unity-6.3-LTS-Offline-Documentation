---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeContainerIsAtomicWriteOnlyAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeContainerIsAtomicWriteOnlyAttribute.html"
source_sha256: b2aeae4aab2071c685aab6a5d4aef9ab0a32373f05f030974d5ecf1e243728fc
---

# NativeContainerIsAtomicWriteOnlyAttribute

class in
Unity.Collections.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Indicates that the native container only allows writing, and can only be written to in safe, parallel contexts.

Use this attribute when defining a concurrent, write-only interface to the data in the native container.  
  
Providing a write-only interface to the data in a native container allows your container to be passed to parallel job types, such as IJobParallelFor, as writable
without restrictions on which indices can be written to, and indicates that none of the portions overlap.   
  
Native container types marked with this attribute must enforce write-only access.   
  
For an alternative method of supporting parallel writing, refer to [NativeContainerSupportsMinMaxWriteRestrictionAttribute](Unity.Collections.LowLevel.Unsafe.NativeContainerSupportsMinMaxWriteRestrictionAttribute.md). For information on creating your own native
container, refer to the User Manual documentation on [Implement a custom native container](../Manual/job-system-custom-nativecontainer.md).
