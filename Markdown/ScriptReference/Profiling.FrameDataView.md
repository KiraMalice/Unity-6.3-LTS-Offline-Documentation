---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.html"
source_sha256: eacb3da5ca58b8430dc2e15050aa1ed60ce9c836fcf65aaefcb970ff3984817c
---

# FrameDataView

class in
UnityEditor.Profiling

## Declaration

```csharp

```

### Description

Base funtionality for accessing the Profiler data.

Provides base access to the Profiler data for a specific frame and thread.  
  
Additional resources: [RawFrameDataView](Profiling.RawFrameDataView.md), [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).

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
