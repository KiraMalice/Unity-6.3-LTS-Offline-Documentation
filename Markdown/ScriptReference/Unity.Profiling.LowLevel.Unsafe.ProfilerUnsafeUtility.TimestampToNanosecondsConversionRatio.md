---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.TimestampToNanosecondsConversionRatio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.TimestampToNanosecondsConversionRatio.html"
source_sha256: bd76ac902a02de00d408742bc0de7edd44c379dfd30ccf27d30b1c71c487810d
---

# [ProfilerUnsafeUtility](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.md).TimestampToNanosecondsConversionRatio

## Declaration

```csharp
public static Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.TimestampConversionRatio TimestampToNanosecondsConversionRatio;
```

### Description

Gets conversion ratio from Profiler timestamp to nanoseconds.

Use to convert profiler timestamp value obtained with [GetTimestamp](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.GetTimestamp.md) to nanoseconds.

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
