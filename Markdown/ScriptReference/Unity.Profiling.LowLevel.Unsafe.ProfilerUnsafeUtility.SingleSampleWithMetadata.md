---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.SingleSampleWithMetadata.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.SingleSampleWithMetadata.html"
source_sha256: 05e513c05fc8eca363611c3fb7afac4566904544659389b36b299da1e451be3b
---

# [ProfilerUnsafeUtility](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.md).SingleSampleWithMetadata

## Declaration

```csharp
public static void SingleSampleWithMetadata(IntPtr markerPtr,
int metadataCount,
void* metadata);
```

### Parameters

| Parameter | Description |
| --- | --- |
| markerPtr | Profiler marker handle. |
| metadataCount | Metadata parameters count. |
| metadata | Unsafe pointer to the ProfilerMarkerData array. |

### Description

Creates profiling sample with a custom name that the *markerPtr* handle and metadata parameters has defined.

Sample created with [SingleSampleWithMetadata](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.SingleSampleWithMetadata.md) shows up as a sample with zero duration in the Profiler hierarchy.
In the Timeline view of the Profiler Window the provided *metadata* is available in the tooltip message.
Use [HierarchyFrameDataView.GetItemMetadata](Profiling.HierarchyFrameDataView.GetItemMetadata.md) to retrieve metadata programmatically.  
  
If *markerPtr* points to a marker with [MarkerFlags.Counter](Unity.Profiling.LowLevel.MarkerFlags.Counter.md) defined, the metadata value can be retrieved with [FrameDataView.GetCounterValueAsInt](Profiling.FrameDataView.GetCounterValueAsInt.md) methods.  
  
**Note:** [SingleSampleWithMetadata](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.SingleSampleWithMetadata.md) is thread safe and can be used in jobified code.  
The low level Profiler API is included in a Release Build.
