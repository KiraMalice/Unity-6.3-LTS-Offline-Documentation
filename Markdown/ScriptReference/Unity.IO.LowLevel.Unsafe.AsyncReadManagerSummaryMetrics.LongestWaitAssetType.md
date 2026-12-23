---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerSummaryMetrics.LongestWaitAssetType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerSummaryMetrics.LongestWaitAssetType.html"
source_sha256: 2ba7a53dd6fb04994a07865e0f57ad5138b96c5ca68f0b3e30a80e0fce22f928
---

# [AsyncReadManagerSummaryMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerSummaryMetrics.md).LongestWaitAssetType

## Declaration

```csharp
public ulong LongestWaitAssetType;
```

### Description

The [asset type ID](../Manual/ClassIDReference.md) for the longest wait time included in the summary calculation.

Note: A value of zero denotes a read where the asset type ID was never set.
