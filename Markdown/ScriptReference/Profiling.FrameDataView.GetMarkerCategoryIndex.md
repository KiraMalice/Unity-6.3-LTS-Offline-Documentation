---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetMarkerCategoryIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetMarkerCategoryIndex.html"
source_sha256: 80a27766310a55a17e9e86d9844e8f99426b32d06a69690efcf3c5f7b184d722
---

# [FrameDataView](Profiling.FrameDataView.md).GetMarkerCategoryIndex

## Declaration

```csharp
public ushort GetMarkerCategoryIndex(int markerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| markerId | Marker identifier. |

### Returns

**ushort**
Returns Profiler category index.

### Description

Gets Profiler marker category for the specific marker identifier.

Use to filter samples data by a specific Profiler category.  
The category index is represented by *ushort* value and refers to one of the following constants in [ProfilerUnsafeUtility](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.md) class:

- [ProfilerUnsafeUtility.CategoryRender](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryRender.md),
- [ProfilerUnsafeUtility.CategoryScripts](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryScripts.md),
- [ProfilerUnsafeUtility.CategoryGUI](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryGUI.md),
- [ProfilerUnsafeUtility.CategoryPhysics](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryPhysics.md),
- [ProfilerUnsafeUtility.CategoryAnimation](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryAnimation.md),
- [ProfilerUnsafeUtility.CategoryAi](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryAi.md),
- [ProfilerUnsafeUtility.CategoryAudio](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryAudio.md),
- [ProfilerUnsafeUtility.CategoryVideo](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryVideo.md),
- [ProfilerUnsafeUtility.CategoryParticles](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryParticles.md),
- [ProfilerUnsafeUtility.CategoryLighting](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryLighting.md),
- [ProfilerUnsafeUtility.CategoryNetwork](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryNetwork.md),
- [ProfilerUnsafeUtility.CategoryLoading](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryLoading.md),
- [ProfilerUnsafeUtility.CategoryOther](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryOther.md),
- [ProfilerUnsafeUtility.CategoryVr](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryVr.md),
- [ProfilerUnsafeUtility.CategoryAllocation](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryAllocation.md),
- [ProfilerUnsafeUtility.CategoryVr](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryVr.md),
- [ProfilerUnsafeUtility.CategoryInput](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryInput.md).

**Throws:**
  
*System.ArgumentException* if *markerId* is invalid.  
  
Additional resources: [GetMarkerId](Profiling.FrameDataView.GetMarkerId.md), [ProfilerUnsafeUtility](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.md).
