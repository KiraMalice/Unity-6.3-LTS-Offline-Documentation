---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.html"
source_sha256: 6ba55021512618fb22a43c1a9980fe6acb2db399ac862713f374979aaa768643
---

# HierarchyFrameDataView

class in
UnityEditor.Profiling

/

Inherits from:[Profiling.FrameDataView](Profiling.FrameDataView.md)

## Declaration

```csharp

```

### Description

Provides access to the Profiler data for a specific frame and thread.

Use *HierarchyFrameDataView* to retrieve Profiler samples structured as a hierarchy.  
This is used in the **Hierachy mode** of the [CPU Usage Profiler](../Manual/ProfilerCPU.md), for example.  
  
The *HierarchyFrameDataView* aggregates the data with time and memory information. Each hierarchy item includes accumulated data of its children.

```csharp
using System;
using System.Collections.Generic;
using UnityEditor.Profiling;
using UnityEditorInternal;

public class Example
{
    List<int> parentsCacheList = new List<int>();
    List<int> childrenCacheList = new List<int>();

    public void ProcessFrameData(int frame)
    {
        using (var frameData = ProfilerDriver.GetHierarchyFrameDataView(frame, 0, HierarchyFrameDataView.ViewModes.Default, HierarchyFrameDataView.columnGcMemory, false))
        {
            int rootId = frameData.GetRootItemID();
            frameData.GetItemDescendantsThatHaveChildren(rootId, parentsCacheList);
            foreach (int parentId in parentsCacheList)
            {
                frameData.GetItemChildren(parentId, childrenCacheList);
                // Process further records
            }
        }
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [columnCalls](Profiling.HierarchyFrameDataView-columnCalls.md) | The Calls column. |
| [columnDontSort](Profiling.HierarchyFrameDataView-columnDontSort.md) | The column identifier that indicates whether sorting is disabled. |
| [columnGcMemory](Profiling.HierarchyFrameDataView-columnGcMemory.md) | The amount of managed allocations within a sample. |
| [columnName](Profiling.HierarchyFrameDataView-columnName.md) | The Profiler Sample Name column. |
| [columnObjectName](Profiling.HierarchyFrameDataView-columnObjectName.md) | The Object Name column. |
| [columnSelfPercent](Profiling.HierarchyFrameDataView-columnSelfPercent.md) | The percentage of the CPU time Unity spends in a sample itself, excluding the time from child samples. |
| [columnSelfTime](Profiling.HierarchyFrameDataView-columnSelfTime.md) | The CPU time in milliseconds that Unity spends in a sample itself, excluding the time from child samples. |
| [columnStartTime](Profiling.HierarchyFrameDataView-columnStartTime.md) | The start time of a call in milliseconds. |
| [columnTotalPercent](Profiling.HierarchyFrameDataView-columnTotalPercent.md) | The percentage of the CPU time Unity spends in a sample, including the time from child samples. |
| [columnTotalTime](Profiling.HierarchyFrameDataView-columnTotalTime.md) | The CPU time in milliseconds that Unity spends in a sample, including the time from child samples. |
| [columnWarningCount](Profiling.HierarchyFrameDataView-columnWarningCount.md) | The amount of samples that are inside a code execution path that is suboptimal for performance. |
| [invalidSampleId](Profiling.HierarchyFrameDataView-invalidSampleId.md) | Index of the invalid item. |

### Properties

| Property | Description |
| --- | --- |
| [sortColumn](Profiling.HierarchyFrameDataView-sortColumn.md) | The column identifier that defines the sort column. |
| [sortColumnAscending](Profiling.HierarchyFrameDataView-sortColumnAscending.md) | Whether the sorting order is ascending, true, or descending, false. |
| [viewMode](Profiling.HierarchyFrameDataView-viewMode.md) | The view mode which defines how data is aggregated. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetItemAncestors](Profiling.HierarchyFrameDataView.GetItemAncestors.md) | Retrieves a list of hierarchy item ancestors. |
| [GetItemCallstack](Profiling.HierarchyFrameDataView.GetItemCallstack.md) | Gets the callstack associated with the specified hierarchy item. |
| [GetItemCategoryIndex](Profiling.HierarchyFrameDataView.GetItemCategoryIndex.md) | Gets Profiler marker category for the specific marker identifier. |
| [GetItemChildren](Profiling.HierarchyFrameDataView.GetItemChildren.md) | Retrieves a list of hierarchy item children. |
| [GetItemColumnData](Profiling.HierarchyFrameDataView.GetItemColumnData.md) | Returns string representation of hierarchy item value associated with the column. |
| [GetItemColumnDataAsDouble](Profiling.HierarchyFrameDataView.GetItemColumnDataAsDouble.md) | Returns double representation of hierarchy item value associated with the column. |
| [GetItemColumnDataAsFloat](Profiling.HierarchyFrameDataView.GetItemColumnDataAsFloat.md) | Returns float representation of hierarchy item value associated with the column. |
| [GetItemColumnDataAsSingle](Profiling.HierarchyFrameDataView.GetItemColumnDataAsSingle.md) | Returns float representation of hierarchy item value associated with the column. |
| [GetItemDepth](Profiling.HierarchyFrameDataView.GetItemDepth.md) | Returns hierarchy level of the item. |
| [GetItemDescendantsThatHaveChildren](Profiling.HierarchyFrameDataView.GetItemDescendantsThatHaveChildren.md) | Use to retrieve a list of a hierarchy item descendants which have other children. |
| [GetItemEntityId](Profiling.HierarchyFrameDataView.GetItemEntityId.md) | Returns EntityId of the UnityEngine.Object associated with the sample. |
| [GetItemMarkerFlags](Profiling.HierarchyFrameDataView.GetItemMarkerFlags.md) | Use to retrieve a marker usage flags. |
| [GetItemMarkerID](Profiling.HierarchyFrameDataView.GetItemMarkerID.md) | Returns Profiler marker which uniquely identifies sample name. |
| [GetItemMarkerIDPath](Profiling.HierarchyFrameDataView.GetItemMarkerIDPath.md) | Use to retrieve a list of a marker identifiers of all hierarchy item parents. |
| [GetItemMergedSampleCallstack](Profiling.HierarchyFrameDataView.GetItemMergedSampleCallstack.md) | Gets the callstack associated with the specified hierarchy item. |
| [GetItemMergedSamplesColumnData](Profiling.HierarchyFrameDataView.GetItemMergedSamplesColumnData.md) | Use to retrieve a values of merged samples of a hierarchy item. |
| [GetItemMergedSamplesColumnDataAsDoubles](Profiling.HierarchyFrameDataView.GetItemMergedSamplesColumnDataAsDoubles.md) | Retrieves the merged samples for a specific hierarchy item. Merged samples are returned as a list of doubles through the outValues param. |
| [GetItemMergedSamplesColumnDataAsFloats](Profiling.HierarchyFrameDataView.GetItemMergedSamplesColumnDataAsFloats.md) | Retrieves the merged samples for a specific hierarchy item. Merged samples are returned as a list of floats through the outValues param. |
| [GetItemMergedSamplesCount](Profiling.HierarchyFrameDataView.GetItemMergedSamplesCount.md) | Return merged samples count represented by the hierarchy item. |
| [GetItemMergedSamplesEntityId](Profiling.HierarchyFrameDataView.GetItemMergedSamplesEntityId.md) | Retrieves the EntityId of the merged samples corresponding to a hierarchy item. |
| [GetItemMergedSamplesMetadata](Profiling.HierarchyFrameDataView.GetItemMergedSamplesMetadata.md) | Returns string representation of hierarchy item metadata value. |
| [GetItemMergedSamplesMetadataAsFloat](Profiling.HierarchyFrameDataView.GetItemMergedSamplesMetadataAsFloat.md) | Returns float representation of hierarchy item metadata value. |
| [GetItemMergedSamplesMetadataAsLong](Profiling.HierarchyFrameDataView.GetItemMergedSamplesMetadataAsLong.md) | Returns long representation of hierarchy item metadata value. |
| [GetItemMergedSamplesMetadataCount](Profiling.HierarchyFrameDataView.GetItemMergedSamplesMetadataCount.md) | Returns metadata count associated with hierarchy item. |
| [GetItemMetadata](Profiling.HierarchyFrameDataView.GetItemMetadata.md) | Returns string representation of hierarchy item metadata value. |
| [GetItemMetadataAsFloat](Profiling.HierarchyFrameDataView.GetItemMetadataAsFloat.md) | Returns float representation of hierarchy item metadata value. |
| [GetItemMetadataAsLong](Profiling.HierarchyFrameDataView.GetItemMetadataAsLong.md) | Returns long representation of hierarchy item metadata value. |
| [GetItemMetadataCount](Profiling.HierarchyFrameDataView.GetItemMetadataCount.md) | Returns metadata count associated with hierarchy item. |
| [GetItemName](Profiling.HierarchyFrameDataView.GetItemName.md) | Gets the sample name associated with the item. |
| [GetItemPath](Profiling.HierarchyFrameDataView.GetItemPath.md) | Retrieves the hierarchy item path as a string. Each level is delimited by forward slashes ('/'). |
| [GetItemRawFrameDataViewIndices](Profiling.HierarchyFrameDataView.GetItemRawFrameDataViewIndices.md) | Retrieves the raw indices of all samples associated with this Hierarchy item identifier. |
| [GetRootItemID](Profiling.HierarchyFrameDataView.GetRootItemID.md) | Gets the identifier for the root tree item. |
| [HasItemChildren](Profiling.HierarchyFrameDataView.HasItemChildren.md) | Checks whether the tree item has children. |
| [ItemContainsRawFrameDataViewIndex](Profiling.HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex.md) | Checks if the provided raw sample index matches any of the raw sample indices associated with this Hierarchy item identifier. |
| [ResolveItemCallstack](Profiling.HierarchyFrameDataView.ResolveItemCallstack.md) | Gets the callstack associated with the specified hierarchy item. |
| [ResolveItemMergedSampleCallstack](Profiling.HierarchyFrameDataView.ResolveItemMergedSampleCallstack.md) | Gets the callstack associated with a specific item sample. |
| [Sort](Profiling.HierarchyFrameDataView.Sort.md) | Sorts the hierarchy view. |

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
