---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsHandleValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsHandleValid.html"
source_sha256: b3d9bab0f9e30bf7be7ad71cdc40d7d23c513149718459a1f384abe818195605
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).IsHandleValid

## Declaration

```csharp
public static bool IsHandleValid(ref Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to check. |

### Returns

**bool**
`true` if the AtomicSafetyHandle is valid, `false` otherwise.

### Description

Checks if an AtomicSafetyHandle is valid.

An `AtomicSafetyHandle` is invalid under the following conditions:  
  
\* The version number it stores no longer matches the version number of the associated entry in the safety system.
\* [AtomicSafetyHandle.Release](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.Release.md) is called on the `AtomicSafetyHandle`, or on another `AtomicSafetyHandle` that references the same memory region.
\* The secondary version number it stores no longer matches the secondary version number of the associated entry in the safety system. This situation happens when [AtomicSafetyHandle.CheckWriteAndBumpSecondaryVersion](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckWriteAndBumpSecondaryVersion.md)
or AtomicSafetyHandle.SetBumpSecondaryVersionOnSchedule are called on the `AtomicSafetyHandle`.   
  
For more information about container version numbers, refer to [Copying NativeContainer structures](../Manual/job-system-copy-nativecontainer.md).
