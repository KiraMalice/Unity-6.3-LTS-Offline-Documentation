---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.UseSecondaryVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.UseSecondaryVersion.html"
source_sha256: 8ceb2c4a61660505ab9169fd47126fdd431003b3d6f55bd65b79962f269d2799
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).UseSecondaryVersion

## Declaration

```csharp
public static void UseSecondaryVersion(ref Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to switch. |

### Description

Switches the AtomicSafetyHandle to the secondary version number.

For a conceptual overview of container version numbers, refer to [Copying NativeContainer structures](../Manual/job-system-copy-nativecontainer.md).
