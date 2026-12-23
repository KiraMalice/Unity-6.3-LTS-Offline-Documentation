---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckExistsAndThrow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckExistsAndThrow.html"
source_sha256: f20bb9022eb088a7a65759ec88fdc990ac552348a4128e3e1057cd19ed332fdc
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).CheckExistsAndThrow

## Declaration

```csharp
public static void CheckExistsAndThrow(ref Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to check. |

### Description

Check if an AtomicSafetyHandle is valid.

Throws an exception if the AtomicSafetyHandle is already destroyed.
An `AtomicSafetyHandle` is invalid under the following conditions:  
  
\* The version number it stores no longer matches the version number of the associated entry in the safety system.
\* [AtomicSafetyHandle.Release](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.Release.md) is called on the `AtomicSafetyHandle`, or on another `AtomicSafetyHandle` that references the same memory region.
\* The secondary version number it stores no longer matches the secondary version number of the associated entry in the safety system. This situation happens when [AtomicSafetyHandle.CheckWriteAndBumpSecondaryVersion](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckWriteAndBumpSecondaryVersion.md)
or AtomicSafetyHandle.SetBumpSecondaryVersionOnSchedule are called on the `AtomicSafetyHandle`.   
  
For more information about container version numbers, refer to [Copying NativeContainer structures](../Manual/job-system-copy-nativecontainer.md).  
  
CheckExistsAndThrow is identical in behavior to [AtomicSafetyHandle.IsHandleValid](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsHandleValid.md), except that it throws an exception when the handle isn't valid, rather than returning `false`.  
  
Additional resources: [AtomicSafetyHandle.IsHandleValid](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsHandleValid.md)
