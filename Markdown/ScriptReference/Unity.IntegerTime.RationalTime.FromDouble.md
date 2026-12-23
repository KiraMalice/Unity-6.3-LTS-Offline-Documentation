---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IntegerTime.RationalTime.FromDouble.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IntegerTime.RationalTime.FromDouble.html"
source_sha256: 5a1261126c72549308b3d6569c7b879268f7d27fe5d456fadeccff53ccd6ca04
---

# [RationalTime](Unity.IntegerTime.RationalTime.md).FromDouble

## Declaration

```csharp
public static Unity.IntegerTime.RationalTime FromDouble(double t,
Unity.IntegerTime.RationalTime.TicksPerSecond ticksPerSecond);
```

### Parameters

| Parameter | Description |
| --- | --- |
| t | The duration in seconds. |
| ticksPerSecond | The rational number representing the number of ticks per second. |

### Description

Converts a floating point number into a RationalTime with an explicit rate.
