---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckGetSecondaryDataPointerAndThrow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckGetSecondaryDataPointerAndThrow.html"
source_sha256: 54245a2b9c44a76fbca7fb189adc1ddb62871b9b9b0c2bb9b0ac7c1b1ca0b9eb
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).CheckGetSecondaryDataPointerAndThrow

## Declaration

```csharp
public static void CheckGetSecondaryDataPointerAndThrow(Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to check. |

### Description

Check whether it's safe to create a memory-aliasing view to a native container.

Use this method when you implement native container methods that create memory-aliasing views, such as `GetEnumerator` or `AsArray`. This method checks whether it is safe to copy the
data pointer to the backing memory of the native container into a new view structure that uses the secondary version number.  
  
This method checks if there are pending jobs that might affect the size of the native container and risk reallocating the container's backing memory. This method doesn't throw an exception if the job writes through an
`AtomicSafetyHandle` that uses a secondary version number.   
  
The difference between this method and `[AtomicSafetyHandle.CheckReadAndThrow](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckReadAndThrow.md)` is that that `CheckReadAndThrow` throws an exception if there are any pending jobs writing to the native container.
`CheckGetSecondaryDataPointerAndThrow` throws an exception only if there is a risk of a job reallocating the native container's backing memory, which makes the data pointer copied to the view invalid.  
  
For more information about secondary version numbers and safe access to dynamic containers, refer to [Copying NativeContainer structures](../Manual/job-system-copy-nativecontainer.md).  
  
Additional resources: [NativeContainerAttribute](Unity.Collections.LowLevel.Unsafe.NativeContainerAttribute.md).
