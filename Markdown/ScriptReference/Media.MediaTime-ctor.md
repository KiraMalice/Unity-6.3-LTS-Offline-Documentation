---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Media.MediaTime-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Media.MediaTime-ctor.html"
source_sha256: da376007ed07a1413bf0b6d1528f934723e3db04260ae9c00303358df66cb00c
---

# MediaTime Constructor

## Declaration

```csharp
public MediaTime(long seconds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| seconds | The number of seconds in the time value. |

### Description

Creates a time value with an integer number of seconds, using 1Hz for the rate.

---

## Declaration

```csharp
public MediaTime(long count,
uint rateNumerator,
uint rateDenominator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| count | The sample count for the time value. |
| rateNumerator | Numerator for the rate used by the time value. |
| rateDenominator | Denominator for the rate used by the time value. |

### Description

Creates a time value for a specified sample count and rate.
