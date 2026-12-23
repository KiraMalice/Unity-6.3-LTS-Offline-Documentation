---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerMarkerData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerMarkerData.html"
source_sha256: 05fbc7c4ef6aa7d06944fac9117d0c47ca4ee6100e0bf841be7a9058ddadedfc
---

# ProfilerMarkerData

struct in
Unity.Profiling.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Describes Profiler metadata parameter that can be associated with a sample.

Used with [ProfilerUnsafeUtility.BeginSampleWithMetadata](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.BeginSampleWithMetadata.md) method.
The [Type](Unity.Profiling.LowLevel.Unsafe.ProfilerMarkerData.Type.md) value defines the data type [Ptr](Unity.Profiling.LowLevel.Unsafe.ProfilerMarkerData.Ptr.md) points to. The value must be a [ProfilerMarkerDataType](Unity.Profiling.LowLevel.ProfilerMarkerDataType.md) enum value.

```csharp
using Unity.Collections.LowLevel.Unsafe;
using Unity.Profiling;
using Unity.Profiling.LowLevel;
using Unity.Profiling.LowLevel.Unsafe;
using System;

class Example
{
    static IntPtr MakeMarkerWithIntMetadata(string name, string paramName)
    {
        var handle = ProfilerUnsafeUtility.CreateMarker(name, ProfilerUnsafeUtility.CategoryScripts, MarkerFlags.Default, 1);
        ProfilerUnsafeUtility.SetMarkerMetadata(handle, 0, paramName, (byte)ProfilerMarkerDataType.Int32, (byte)ProfilerMarkerDataUnit.Count);
        return handle;
    }

    static readonly IntPtr markerHandle = MakeMarkerWithIntMetadata("MyMarker", "Work Idx");

    static unsafe void DoWork(int num)
    {
        var metadata = stackalloc ProfilerMarkerData[1];
        metadata[0].Type = (byte)ProfilerMarkerDataType.Int32;
        metadata[0].Size = (uint)UnsafeUtility.SizeOf<int>();
        metadata[0].Ptr = UnsafeUtility.AddressOf(ref num);
        ProfilerUnsafeUtility.BeginSampleWithMetadata(markerHandle, 1, metadata);
        //...
        ProfilerUnsafeUtility.EndSample(markerHandle);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [Ptr](Unity.Profiling.LowLevel.Unsafe.ProfilerMarkerData.Ptr.md) | Raw pointer to the metadata value. |
| [Size](Unity.Profiling.LowLevel.Unsafe.ProfilerMarkerData.Size.md) | Size of the metadata value in bytes. |
| [Type](Unity.Profiling.LowLevel.Unsafe.ProfilerMarkerData.Type.md) | Metadata type. |
