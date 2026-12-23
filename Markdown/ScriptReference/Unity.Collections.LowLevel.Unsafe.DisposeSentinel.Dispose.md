---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.DisposeSentinel.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.DisposeSentinel.Dispose.html"
source_sha256: 0744969837b585ba972ad689bbbc0426e6b1ed5d179c0a5623b4b06c8b1fb58d
---

# [DisposeSentinel](Unity.Collections.LowLevel.Unsafe.DisposeSentinel.md).Dispose

## Declaration

```csharp
public static void Dispose(ref Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle safety,
ref Unity.Collections.LowLevel.Unsafe.DisposeSentinel sentinel);
```

### Parameters

| Parameter | Description |
| --- | --- |
| safety | The `AtomicSafetyHandle` returned when invoking the **Create** method. |
| sentinel | The `DisposeSentinel` to clear. |

### Description

Releases the `AtomicSafetyHandle` and clears the `DisposeSentinel`.

If the `AtomicSafetyHandle` can't be released, which usually happens either because a job is accessing the data or because the handle
has already been released, an exception is thrown.
