---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.html"
source_sha256: b4d6c9544b76a84e38c53bf5973bd974678cf00b5ff1f46b8ba689aaddee2fc6
---

# RawFrameDataView

class in
UnityEditor.Profiling

/

Inherits from:[Profiling.FrameDataView](Profiling.FrameDataView.md)

## Declaration

```csharp

```

### Description

Provides access to the Profiler data for a specific frame and thread.

Use *RawFrameDataView* to retrieve unstructured Profiler samples data for the particular frame.  
The order of samples is determined by the order they are generated in the code.  
  
*RawFrameDataView* can quickly iterate over all samples in the frame without any internal allocations.

```csharp
using System;
using Unity.Collections;
using UnityEditor.Profiling;
using UnityEditorInternal;
using UnityEngine;
using UnityEngine.Profiling;

public class Example
{
    public static long GetGCAllocs(int frameIndex)
    {
        long totalGcAllocSize = 0;

        int gcAllocMarkerId = FrameDataView.invalidMarkerId;

        for (int threadIndex = 0;; ++threadIndex)
        {
            using (RawFrameDataView frameData = ProfilerDriver.GetRawFrameDataView(frameIndex, threadIndex))
            {
                if (!frameData.valid)
                    break;

                if (gcAllocMarkerId == FrameDataView.invalidMarkerId)
                {
                    gcAllocMarkerId = frameData.GetMarkerId("GC.Alloc");
                    if (gcAllocMarkerId == FrameDataView.invalidMarkerId)
                        break;
                }

                int sampleCount = frameData.sampleCount;
                for (int i = 0; i < sampleCount; ++i)
                {
                    if (gcAllocMarkerId != frameData.GetSampleMarkerId(i))
                        continue;

                    long gcAllocSize = frameData.GetSampleMetadataAsLong(i, 0);
                    totalGcAllocSize += gcAllocSize;
                }
            }
        }

        return totalGcAllocSize;
    }
}
```

Additional resources: [FrameDataView](Profiling.FrameDataView.md), [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).

### Static Properties

| Property | Description |
| --- | --- |
| [invalidSampleIndex](Profiling.RawFrameDataView-invalidSampleIndex.md) | This constant defines a sample index that does not match any valid Profiler Sample. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetFlowEvents](Profiling.RawFrameDataView.GetFlowEvents.md) | Gets all flow events for the current frame and thread. |
| [GetSampleCallstack](Profiling.RawFrameDataView.GetSampleCallstack.md) | Gets the callstack associated with the specified sample. |
| [GetSampleCategoryIndex](Profiling.RawFrameDataView.GetSampleCategoryIndex.md) | Gets Profiler marker category for the specific sample. |
| [GetSampleChildrenCount](Profiling.RawFrameDataView.GetSampleChildrenCount.md) | Gets amount of child samples for the specific sample. |
| [GetSampleChildrenCountRecursive](Profiling.RawFrameDataView.GetSampleChildrenCountRecursive.md) | Gets amount of direct and indirect child samples for the specific sample. |
| [GetSampleFlags](Profiling.RawFrameDataView.GetSampleFlags.md) | Gets Profiler marker flags for the specific sample. |
| [GetSampleFlowEvents](Profiling.RawFrameDataView.GetSampleFlowEvents.md) | Gets the flow events that originate from the specific sample. |
| [GetSampleMarkerId](Profiling.RawFrameDataView.GetSampleMarkerId.md) | Gets Profiler marker indentifier which uniquely identifies sample name. |
| [GetSampleMetadataAsDouble](Profiling.RawFrameDataView.GetSampleMetadataAsDouble.md) | Gets sample metadata value as double. |
| [GetSampleMetadataAsFloat](Profiling.RawFrameDataView.GetSampleMetadataAsFloat.md) | Gets sample metadata value as float. |
| [GetSampleMetadataAsInt](Profiling.RawFrameDataView.GetSampleMetadataAsInt.md) | Gets sample metadata value as integer. |
| [GetSampleMetadataAsLong](Profiling.RawFrameDataView.GetSampleMetadataAsLong.md) | Gets sample metadata value as long. |
| [GetSampleMetadataAsSpan](Profiling.RawFrameDataView.GetSampleMetadataAsSpan.md) | Returns Span<T> representation of sample metadata. |
| [GetSampleMetadataAsString](Profiling.RawFrameDataView.GetSampleMetadataAsString.md) | Gets sample metadata value as string. |
| [GetSampleMetadataCount](Profiling.RawFrameDataView.GetSampleMetadataCount.md) | Gets metadata count associated with the specific sample. |
| [GetSampleName](Profiling.RawFrameDataView.GetSampleName.md) | Gets the name of the specific sample. |
| [GetSampleStartTimeMs](Profiling.RawFrameDataView.GetSampleStartTimeMs.md) | Gets the start time of the sample. The amount of time is expressed in milliseconds. |
| [GetSampleStartTimeNs](Profiling.RawFrameDataView.GetSampleStartTimeNs.md) | Gets the start time of the sample. The amount of time is expressed in nanoseconds. |
| [GetSampleTimeMs](Profiling.RawFrameDataView.GetSampleTimeMs.md) | Gets the duration of sample. The amount of time is expressed in milliseconds. |
| [GetSampleTimeNs](Profiling.RawFrameDataView.GetSampleTimeNs.md) | Gets the duration of sample. The amount of time is expressed in nanoseconds. |

### Inherited Members

### Static Properties

| Property | Description |
| --- | --- |
| [invalidMarkerId](Profiling.FrameDataView-invalidMarkerId.md) | Identifier of the invalid marker. |
| [invalidThreadId](Profiling.FrameDataView-invalidThreadId.md) | This constant defines a thread id that does not match any valid thread's id. |
| [invalidThreadIndex](Profiling.FrameDataView-invalidThreadIndex.md) | This constant defines a thread index that does not match any valid thread's index. |

### Properties

| Property | Description |
| --- | --- |
| [frameFps](Profiling.FrameDataView-frameFps.md) | The current frames per second (FPS) for the frame. |
| [frameGpuTimeMs](Profiling.FrameDataView-frameGpuTimeMs.md) | The amount of GPU frame time in milliseconds. |
| [frameGpuTimeNs](Profiling.FrameDataView-frameGpuTimeNs.md) | The amount of GPU frame time in nanoseconds. |
| [frameIndex](Profiling.FrameDataView-frameIndex.md) | The frame index for the FrameDataView. |
| [frameStartTimeMs](Profiling.FrameDataView-frameStartTimeMs.md) | The start time of CPU frame in milliseconds. |
| [frameStartTimeNs](Profiling.FrameDataView-frameStartTimeNs.md) | The start time of CPU frame in nanoseconds. |
| [frameTimeMs](Profiling.FrameDataView-frameTimeMs.md) | The amount of CPU frame time in milliseconds. |
| [frameTimeNs](Profiling.FrameDataView-frameTimeNs.md) | The amount of CPU frame time in nanoseconds. |
| [maxDepth](Profiling.FrameDataView-maxDepth.md) | Maximum child samples levels in the thread data. |
| [sampleCount](Profiling.FrameDataView-sampleCount.md) | The amount of samples in the frame for the thread. |
| [threadGroupName](Profiling.FrameDataView-threadGroupName.md) | The name of the group that the thread belongs to. |
| [threadId](Profiling.FrameDataView-threadId.md) | Persistent identifier associated with the thread. |
| [threadIndex](Profiling.FrameDataView-threadIndex.md) | The index of the thread in the current frame. |
| [threadName](Profiling.FrameDataView-threadName.md) | Name of the thread. |
| [valid](Profiling.FrameDataView-valid.md) | True after the frame data for the thread is processed and ready for retrieval. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetAllCategories](Profiling.FrameDataView.GetAllCategories.md) | Gets all the available Profiler Categories for the current profiling session. |
| [GetCategoryInfo](Profiling.FrameDataView.GetCategoryInfo.md) | Gets the Profiler category information for a given category ID. |
| [GetCounterValueAsDouble](Profiling.FrameDataView.GetCounterValueAsDouble.md) | Gets the last value of a counter marker in the frame as a double data type'. |
| [GetCounterValueAsFloat](Profiling.FrameDataView.GetCounterValueAsFloat.md) | Gets the last value of a counter marker in the frame as a float data type'. |
| [GetCounterValueAsInt](Profiling.FrameDataView.GetCounterValueAsInt.md) | Gets the last value of a counter marker in the frame as an int data type'. |
| [GetCounterValueAsLong](Profiling.FrameDataView.GetCounterValueAsLong.md) | Gets the last value of a counter marker in the frame as a long data type. |
| [GetCounterValuePtr](Profiling.FrameDataView.GetCounterValuePtr.md) | Gets unsafe pointer to the last value of a counter marker in the frame. |
| [GetFrameMetaData](Profiling.FrameDataView.GetFrameMetaData.md) | Retrieves metadata associated with the frame. |
| [GetFrameMetaDataCount](Profiling.FrameDataView.GetFrameMetaDataCount.md) | Gets the total number of metadata chunks for each id and tag pair in the frame. |
| [GetGfxResourceInfo](Profiling.FrameDataView.GetGfxResourceInfo.md) | Gets information for a given graphics resource identifier. |
| [GetMarkerCategoryIndex](Profiling.FrameDataView.GetMarkerCategoryIndex.md) | Gets Profiler marker category for the specific marker identifier. |
| [GetMarkerFlags](Profiling.FrameDataView.GetMarkerFlags.md) | Gets Profiler marker flags for the specific marker identifier. |
| [GetMarkerId](Profiling.FrameDataView.GetMarkerId.md) | Get Profiler marker identifier for a specific name. |
| [GetMarkerMetadataInfo](Profiling.FrameDataView.GetMarkerMetadataInfo.md) | Gets Profiler marker metadata information for the specific marker identifier. |
| [GetMarkerName](Profiling.FrameDataView.GetMarkerName.md) | Gets Profiler marker name for the specific marker identifier. |
| [GetMarkers](Profiling.FrameDataView.GetMarkers.md) | Gets all available markers for the current profiling session. |
| [GetSessionMetaData](Profiling.FrameDataView.GetSessionMetaData.md) | Retrieves the metadata of the session this frame occurred in as a NativeArray. |
| [GetSessionMetaDataCount](Profiling.FrameDataView.GetSessionMetaDataCount.md) | Gets the total number of metadata chunks for each id and tag pair in the Profiler session. |
| [GetUnityObjectInfo](Profiling.FrameDataView.GetUnityObjectInfo.md) | Gets the UnityEngine.Object information for a given Instance ID. |
| [GetUnityObjectNativeTypeInfo](Profiling.FrameDataView.GetUnityObjectNativeTypeInfo.md) | Gets native Unity type intormation. |
| [GetUnityObjectNativeTypeInfoCount](Profiling.FrameDataView.GetUnityObjectNativeTypeInfoCount.md) | Returns native types count in the capture. |
| [HasCounterValue](Profiling.FrameDataView.HasCounterValue.md) | Returns true for a marker that includes a counter in the active frame. |
| [ResolveMethodInfo](Profiling.FrameDataView.ResolveMethodInfo.md) | Returns method name and location information for the specified method address. |
