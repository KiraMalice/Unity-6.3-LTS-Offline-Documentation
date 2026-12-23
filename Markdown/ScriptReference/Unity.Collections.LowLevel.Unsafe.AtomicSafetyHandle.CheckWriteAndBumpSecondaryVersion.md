---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckWriteAndBumpSecondaryVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckWriteAndBumpSecondaryVersion.html"
source_sha256: 6159ea5c7fe38eb230b73cc12a6240c745a40e173b5d8896cf258fb30e41b5dc
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).CheckWriteAndBumpSecondaryVersion

## Declaration

```csharp
public static void CheckWriteAndBumpSecondaryVersion(Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to check. |

### Description

Check whether the referenced native container can be written to and increment the secondary version number if so.

For more information about native container version numbers, refer to [Copying NativeContainer structures](../Manual/job-system-copy-nativecontainer.md).
