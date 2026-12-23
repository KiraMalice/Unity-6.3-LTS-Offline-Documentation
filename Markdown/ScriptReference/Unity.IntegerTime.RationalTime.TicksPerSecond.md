---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IntegerTime.RationalTime.TicksPerSecond.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IntegerTime.RationalTime.TicksPerSecond.html"
source_sha256: 28d5a7fd4590721fedda399644fc8cd85a390b33ebff96b290d78fffc73568a3
---

# TicksPerSecond

struct in
Unity.IntegerTime

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The number of ticks per second ( rate ) of the discrete time, expressed as a rational number.

### Static Properties

| Property | Description |
| --- | --- |
| [DefaultTicksPerSecond](Unity.IntegerTime.RationalTime.TicksPerSecond.DefaultTicksPerSecond.md) | The default rate is 141120000 ticks per second. This value can represent most frame rates in a lossless way. |
| [TicksPerSecond11988](Unity.IntegerTime.RationalTime.TicksPerSecond.TicksPerSecond11988.md) | 120 Frames per second drop-frame. |
| [TicksPerSecond120](Unity.IntegerTime.RationalTime.TicksPerSecond.TicksPerSecond120.md) | 120 Frames per second. |
| [TicksPerSecond2397](Unity.IntegerTime.RationalTime.TicksPerSecond.TicksPerSecond2397.md) | 24 Frames per second drop-frame. |
| [TicksPerSecond24](Unity.IntegerTime.RationalTime.TicksPerSecond.TicksPerSecond24.md) | 24 Frames per second. |
| [TicksPerSecond2425](Unity.IntegerTime.RationalTime.TicksPerSecond.TicksPerSecond2425.md) | 25 Frames per second drop-frame. |
| [TicksPerSecond25](Unity.IntegerTime.RationalTime.TicksPerSecond.TicksPerSecond25.md) | 25 Frames per second. |
| [TicksPerSecond2997](Unity.IntegerTime.RationalTime.TicksPerSecond.TicksPerSecond2997.md) | 30 Frames per second drop-frame. |
| [TicksPerSecond30](Unity.IntegerTime.RationalTime.TicksPerSecond.TicksPerSecond30.md) | 30 Frames per second. |
| [TicksPerSecond50](Unity.IntegerTime.RationalTime.TicksPerSecond.TicksPerSecond50.md) | 50 Frames per second. |
| [TicksPerSecond5994](Unity.IntegerTime.RationalTime.TicksPerSecond.TicksPerSecond5994.md) | 60 Frames per second drop-frame. |
| [TicksPerSecond60](Unity.IntegerTime.RationalTime.TicksPerSecond.TicksPerSecond60.md) | 60 Frames per second. |

### Properties

| Property | Description |
| --- | --- |
| [Denominator](Unity.IntegerTime.RationalTime.TicksPerSecond.Denominator.md) | Returns the denominator. |
| [Numerator](Unity.IntegerTime.RationalTime.TicksPerSecond.Numerator.md) | Returns the numerator. |
| [Valid](Unity.IntegerTime.RationalTime.TicksPerSecond.Valid.md) | Returns whether the rate is valid. An invalid rate has a 0 denominator. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RationalTime.TicksPerSecond](Unity.IntegerTime.RationalTime.TicksPerSecond-ctor.md) | Constructor that builds a rational TicksPerSecond. The fraction is immediately reduced. |

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](Unity.IntegerTime.RationalTime.TicksPerSecond.Equals.md) | Returns whether two values are equal. |
