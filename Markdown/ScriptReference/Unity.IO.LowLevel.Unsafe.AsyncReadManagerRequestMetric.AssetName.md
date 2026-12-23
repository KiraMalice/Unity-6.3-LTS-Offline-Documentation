---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.AssetName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.AssetName.html"
source_sha256: 950bb91fbce706b77b2f8f2a37a56509257472d85dfb9dceca7532cd3882e9fb
---

# [AsyncReadManagerRequestMetric](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.md).AssetName

## Declaration

```csharp
public string AssetName;
```

### Description

The name of the asset being read.

Note: This will often be empty, due to many reads not being directly relatable to assets, or subsystems that are unable to get contextual information of the read.
