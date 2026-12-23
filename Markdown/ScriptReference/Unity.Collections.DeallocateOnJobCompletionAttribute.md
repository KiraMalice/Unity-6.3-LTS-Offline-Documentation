---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.DeallocateOnJobCompletionAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.DeallocateOnJobCompletionAttribute.html"
source_sha256: 915ea3cf2f1842018aff69b21833901ed50f0f10c7286c3a5e950cfd7c1554d3
---

# DeallocateOnJobCompletionAttribute

class in
Unity.Collections

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Automatically deallocates a native container when a job is finished.

Use this attribute on native container fields marked with [NativeContainerSupportsDeallocateOnJobCompletionAttribute](Unity.Collections.LowLevel.Unsafe.NativeContainerSupportsDeallocateOnJobCompletionAttribute.md) in a job struct.
In particular, fields of type NativeArray can be automatically deallocated with this attribute. When the job finishes execution, the job system automatically
deallocates the native container.  
  
 Additional resources: [NativeContainerSupportsDeallocateOnJobCompletionAttribute](Unity.Collections.LowLevel.Unsafe.NativeContainerSupportsDeallocateOnJobCompletionAttribute.md)
