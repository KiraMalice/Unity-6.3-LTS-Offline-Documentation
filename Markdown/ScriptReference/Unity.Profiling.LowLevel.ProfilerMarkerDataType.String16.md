---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.ProfilerMarkerDataType.String16.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.ProfilerMarkerDataType.String16.html"
source_sha256: 665f0df2e21cce5bd09df2cac2605070b727c6459502fab3d14958a2c97f250a
---

# [ProfilerMarkerDataType](Unity.Profiling.LowLevel.ProfilerMarkerDataType.md).String16

## Declaration

```csharp

```

### Description

Indicates that [ProfilerMarkerData.Ptr](Unity.Profiling.LowLevel.Unsafe.ProfilerMarkerData.Ptr.md) points to a **char\***.

Use [String16](Unity.Profiling.LowLevel.ProfilerMarkerDataType.String16.md) to pass string data to the [ProfilerUnsafeUtility.BeginSampleWithMetadata](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.BeginSampleWithMetadata.md).  
  
**Note:** The size of the string must be set in bytes including the null terminator.

```csharp
using System.Diagnostics;
using System.Runtime.CompilerServices;
using Unity.Profiling;
using Unity.Profiling.LowLevel;
using Unity.Profiling.LowLevel.Unsafe;

public static class ProfilerMarkerExtension
{
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    [Conditional("ENABLE_PROFILER")]
    public static unsafe void Begin(this ProfilerMarker marker, string metadata)
    {
        var data = new ProfilerMarkerData();
        data.Type = (byte)ProfilerMarkerDataType.String16;
        fixed(char* c = metadata)
        {
            data.Size = ((uint)metadata.Length + 1) * 2;
            data.Ptr = c;
            ProfilerUnsafeUtility.BeginSampleWithMetadata(marker.Handle, 1, &data);
        }
    }
}
```
