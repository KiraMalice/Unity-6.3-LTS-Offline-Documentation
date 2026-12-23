---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetBumpSecondaryVersionOnScheduleWrite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetBumpSecondaryVersionOnScheduleWrite.html"
source_sha256: 3ee7cdb84696ae03392054db3f87df0984e8d64155603263488464e05aad63ac
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).SetBumpSecondaryVersionOnScheduleWrite

## Declaration

```csharp
public static void SetBumpSecondaryVersionOnScheduleWrite(Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to check. |
| value | Use `true` to bump the secondary version number on schedule. |

### Description

Sets whether to automatically bump the secondary version when scheduling a job that has write access to the AtomicSafetyHandle.

For example, NativeList sets this on its AtomicSafetyHandle, which cause any aliased NativeArrays (created using `AsArray()`) to be
invalidated whenever a job is scheduled that uses this NativeList without the `[ReadOnly]` attribute.  
  
For more information about container version numbers, refer to [Copying NativeContainer structures](../Manual/job-system-copy-nativecontainer.md).
