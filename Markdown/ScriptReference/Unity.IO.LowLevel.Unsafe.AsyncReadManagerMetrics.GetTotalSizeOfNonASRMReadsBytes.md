---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetTotalSizeOfNonASRMReadsBytes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetTotalSizeOfNonASRMReadsBytes.html"
source_sha256: cfc5f5991e5b93e75a95952de3cd5354a1bd3a74947971a96655336b2fa72a8b
---

# [AsyncReadManagerMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.md).GetTotalSizeOfNonASRMReadsBytes

## Declaration

```csharp
public static ulong GetTotalSizeOfNonASRMReadsBytes(bool emptyAfterRead);
```

### Parameters

| Parameter | Description |
| --- | --- |
| emptyAfterRead | Set to `true` to reset the underlying data counter to zero after calling this function. Set to `false` if you want each call to this function to return the running, cumulative total. |

### Returns

**ulong**
Number of bytes of data read through systems other than the [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md) since you started metrics collection or you cleared this data counter by setting `emptyAfterRead` to `true`.

### Description

Returns the amount of data (in bytes) read through systems other than the [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md).
