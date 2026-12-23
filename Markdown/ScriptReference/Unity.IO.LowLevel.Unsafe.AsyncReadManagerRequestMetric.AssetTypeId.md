---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.AssetTypeId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.AssetTypeId.html"
source_sha256: 63d88d68e1e3fc425b1d7bf6dfcaee80460caa5305ead3fdf4a9ee81e03a7c76
---

# [AsyncReadManagerRequestMetric](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.md).AssetTypeId

## Declaration

```csharp
public ulong AssetTypeId;
```

### Description

The [type ID](../Manual/ClassIDReference.md) of the asset being read in the read request.

Note: This will often be empty, due to many reads not being directly relatable to assets, or subsystems that are unable to get contextual information of the read.
