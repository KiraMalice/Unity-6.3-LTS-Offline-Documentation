---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IntegerTime.RationalTimeExtensions.Convert.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IntegerTime.RationalTimeExtensions.Convert.html"
source_sha256: a586654665d432194e3615076b507ff59284e6e43ba8851218393835393717a3
---

# [RationalTimeExtensions](Unity.IntegerTime.RationalTimeExtensions.md).Convert

## Declaration

```csharp
public static Unity.IntegerTime.RationalTime Convert(Unity.IntegerTime.RationalTime time,
Unity.IntegerTime.RationalTime.TicksPerSecond rate);
```

### Parameters

| Parameter | Description |
| --- | --- |
| t | The value to convert. |
| r | The new Rate. |

### Returns

**RationalTime**
A new instance of RationalTime representing as closely as possible the same number of seconds.

### Description

Converts a RationalTime from one rate to another. This is lossless unless it triggers an overflow.
