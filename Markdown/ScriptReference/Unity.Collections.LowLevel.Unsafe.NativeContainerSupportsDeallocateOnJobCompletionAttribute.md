---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeContainerSupportsDeallocateOnJobCompletionAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeContainerSupportsDeallocateOnJobCompletionAttribute.html"
source_sha256: 69de167e3942f1abd7574dcb3c32c282b08be5920feda6dc4eb6904935aa4cc3
---

# NativeContainerSupportsDeallocateOnJobCompletionAttribute

class in
Unity.Collections.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Indicates that a NativeContainer can be automatically deallocated when a job is complete.

Apply this attribute to native container types that you want to automatically deallocate with [DeallocateOnJobCompletionAttribute](Unity.Collections.DeallocateOnJobCompletionAttribute.md).
The native container must contain the following fields:

- A field named `m_Buffer` of a pointer type.
- A field named `m_AllocatorLabel` of type [Allocator](Unity.Collections.Allocator.md).

The job system uses the values of these fields to automatically deallocate the native container on job completion.
Additional resources: [DeallocateOnJobCompletionAttribute](Unity.Collections.DeallocateOnJobCompletionAttribute.md)

```csharp
      [NativeDisableUnsafePtrRestriction]
      internal void*                  m_Buffer;
      internal Allocator              m_AllocatorLabel;
#if ENABLE_UNITY_COLLECTIONS_CHECKS
      [NativeSetClassTypeToNullOnSchedule]
      internal DisposeSentinel        m_DisposeSentinel;
#endif
```
