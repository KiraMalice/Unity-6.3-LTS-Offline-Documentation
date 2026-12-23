---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.Timestamp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.Timestamp.html"
source_sha256: b2b0db01bcc55085607eab6db5eaa53f766ed8ffc8b266ab62cdd998f2fb597b
---

# [ProfilerUnsafeUtility](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.md).Timestamp

## Declaration

```csharp
public static long Timestamp;
```

### Description

Gets Profiler timestamp.

Use to measure time intervals with the same accuracy as Unity Profiler.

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
