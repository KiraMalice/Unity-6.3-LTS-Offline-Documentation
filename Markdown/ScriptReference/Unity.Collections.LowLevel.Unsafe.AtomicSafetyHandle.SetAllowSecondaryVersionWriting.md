---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetAllowSecondaryVersionWriting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetAllowSecondaryVersionWriting.html"
source_sha256: ac69d4aea67957651325580eb82a053274784ae2e790a98a43211eb045060ffa
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).SetAllowSecondaryVersionWriting

## Declaration

```csharp
public static void SetAllowSecondaryVersionWriting(Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle,
bool allowWriting);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle of the NativeContainer. |
| allowWriting | If true, allows write access to the NativeContainer for AtomicSafetyHandles that use secondary version number. If false, handles that usse a secondary version number only have read access to the NativeContainer. |

### Description

Sets whether other AtomicSafetyHandles that use a secondary version number can write to the NativeContainer protected by a given AtomicSafetyHandle.

Additional resources: [AtomicSafetyHandle.UseSecondaryVersion](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.UseSecondaryVersion.md), [Copying NativeContainer structures](../Manual/job-system-copy-nativecontainer.md).
