---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.ProfilerMarkerDataType.Blob8.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.ProfilerMarkerDataType.Blob8.html"
source_sha256: b71f9189f137c7c882e0ddeb79221e8c7de2196445b490fcc2c01ea9d87ee111
---

# [ProfilerMarkerDataType](Unity.Profiling.LowLevel.ProfilerMarkerDataType.md).Blob8

## Declaration

```csharp

```

### Description

Indicates that [ProfilerMarkerData.Ptr](Unity.Profiling.LowLevel.Unsafe.ProfilerMarkerData.Ptr.md) points to a raw byte array.

Use [Blob8](Unity.Profiling.LowLevel.ProfilerMarkerDataType.Blob8.md) to arbitrary binary data to the [ProfilerUnsafeUtility.BeginSampleWithMetadata](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.BeginSampleWithMetadata.md).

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
    public static unsafe void Begin(this ProfilerMarker marker, byte* metadata, uint metadataSize)
    {
        var data = new ProfilerMarkerData();
        data.Type = (byte)ProfilerMarkerDataType.Blob8;
        data.Size = metadataSize;
        data.Ptr = metadata;
        ProfilerUnsafeUtility.BeginSampleWithMetadata(marker.Handle, 1, &data);
    }
}
```
