---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleCategoryIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleCategoryIndex.html"
source_sha256: b2ff77cc45df3ab44792aaeab1f58c6b9fcc9bc0b1d575759f10253b2fc92f62
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleCategoryIndex

## Declaration

```csharp
public ushort GetSampleCategoryIndex(int sampleIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |

### Returns

**ushort**
Returns Profiler category index.

### Description

Gets Profiler marker category for the specific sample.

Use Profiler category to filter samples produced by a specific subsystem, e.g. Rendering, Audio.  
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
- ProfilerUnsafeUtility.CategoryLightning,
- [ProfilerUnsafeUtility.CategoryNetwork](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryNetwork.md),
- [ProfilerUnsafeUtility.CategoryLoading](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryLoading.md),
- [ProfilerUnsafeUtility.CategoryOther](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryOther.md),
- [ProfilerUnsafeUtility.CategoryVr](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryVr.md),
- [ProfilerUnsafeUtility.CategoryAllocation](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryAllocation.md),
- [ProfilerUnsafeUtility.CategoryVr](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryVr.md),
- [ProfilerUnsafeUtility.CategoryInput](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryInput.md).

Additional resources: [FrameDataView.GetMarkerId](Profiling.FrameDataView.GetMarkerId.md), [ProfilerUnsafeUtility](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.md).
