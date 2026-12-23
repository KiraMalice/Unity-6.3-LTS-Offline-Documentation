---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.TimestampConversionRatio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.TimestampConversionRatio.html"
source_sha256: c1c5b7fe4ecad3538e0848d9a579d152b0024b0da16a178e576f14c437c6bc11
---

# TimestampConversionRatio

struct in
Unity.Profiling.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Fraction that converts the Profiler timestamp to nanoseconds.

Use to convert the Profiler timestamp value obtained with [GetTimestamp](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.GetTimestamp.md) to nanoseconds.

```csharp
using Unity.Profiling.LowLevel.Unsafe;

public class Example
{
    public static long ElapsedNanoseconds(long startTimestamp)
    {
        long now = ProfilerUnsafeUtility.Timestamp;
        var conversionRatio = ProfilerUnsafeUtility.TimestampToNanosecondsConversionRatio;
        return (now - startTimestamp) * conversionRatio.Numerator / conversionRatio.Denominator;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [Denominator](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.TimestampConversionRatio.Denominator.md) | Denominator of timestamp to nanoseconds conversion fraction. |
| [Numerator](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.TimestampConversionRatio.Numerator.md) | Numerator of timestamp to nanoseconds conversion fraction. |
