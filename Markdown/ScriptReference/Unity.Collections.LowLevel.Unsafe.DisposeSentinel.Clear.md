---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.DisposeSentinel.Clear.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.DisposeSentinel.Clear.html"
source_sha256: 822a8490739167a00915e85e508325b3a9e2865cdaddd7b05e1741a8175a5cc9
---

# [DisposeSentinel](Unity.Collections.LowLevel.Unsafe.DisposeSentinel.md).Clear

## Declaration

```csharp
public static void Clear(ref Unity.Collections.LowLevel.Unsafe.DisposeSentinel sentinel);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sentinel | The `DisposeSentinel` to clear. |

### Description

Clears the `DisposeSentinel`.

A `DisposeSentinel` is usually cleared when the related `NativeContainer` is disposed.
