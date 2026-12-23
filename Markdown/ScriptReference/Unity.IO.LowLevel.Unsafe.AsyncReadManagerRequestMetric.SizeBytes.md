---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.SizeBytes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.SizeBytes.html"
source_sha256: 24e294d8f5171abad1c27189ff7395d2d28f658020ebb8db9ee466a38fa947c3
---

# [AsyncReadManagerRequestMetric](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.md).SizeBytes

## Declaration

```csharp
public ulong SizeBytes;
```

### Description

The size of the read request, in bytes.

For [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md) operations, the size reported by this metric corresponds to the value specified in the [ReadCommand.Size](Unity.IO.LowLevel.Unsafe.ReadCommand.Size.md) field.
