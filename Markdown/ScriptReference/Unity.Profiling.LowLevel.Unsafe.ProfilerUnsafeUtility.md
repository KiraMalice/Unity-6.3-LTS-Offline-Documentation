---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.html"
source_sha256: 788e2a6f94c5fd806481be3af6a14650c7defa44fbad43fdd098d6b5ec67b5d0
---

# ProfilerUnsafeUtility

class in
Unity.Profiling.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Utility class which provides access to low level Profiler API.

Use *ProfilerUnsafeUtility* methods to build a high-level profiling primitive.  
The low level Profiler API is included in a Release Build.

### Static Properties

| Property | Description |
| --- | --- |
| [CategoryAi](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryAi.md) | AI and NavMesh Profiler category. |
| [CategoryAllocation](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryAllocation.md) | Memory allocation Profiler category. |
| [CategoryAnimation](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryAnimation.md) | Animation Profiler category. |
| [CategoryAudio](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryAudio.md) | Audio system Profiler category. |
| [CategoryFileIO](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryFileIO.md) | File IO Profiler category. |
| [CategoryGUI](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryGUI.md) | UI Profiler category. |
| [CategoryInput](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryInput.md) | Input system Profiler category. |
| [CategoryInternal](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryInternal.md) | Internal Unity systems Profiler category. |
| [CategoryLighting](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryLighting.md) | Global Illumination Profiler category. |
| [CategoryLoading](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryLoading.md) | Loading system Profiler category. |
| [CategoryNetwork](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryNetwork.md) | Networking system Profiler category. |
| [CategoryOther](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryOther.md) | Uncategorized Profiler category. |
| [CategoryParticles](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryParticles.md) | Particle system Profiler category. |
| [CategoryPhysics](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryPhysics.md) | Physics system Profiler category. |
| [CategoryPhysics2D](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryPhysics2D.md) | Physics 2D system Profiler category. |
| [CategoryRender](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryRender.md) | Rendering system Profiler category. |
| [CategoryScripts](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryScripts.md) | Generic C# code Profiler category. |
| [CategoryVideo](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryVideo.md) | Video system Profiler category. |
| [CategoryVirtualTexturing](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryVirtualTexturing.md) | Virtual Texturing system Profiler category. |
| [CategoryVr](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryVr.md) | VR systen Profiler category. |
| [Timestamp](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.Timestamp.md) | Gets Profiler timestamp. |
| [TimestampToNanosecondsConversionRatio](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.TimestampToNanosecondsConversionRatio.md) | Gets conversion ratio from Profiler timestamp to nanoseconds. |

### Static Methods

| Method | Description |
| --- | --- |
| [BeginSample](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.BeginSample.md) | Starts profiling a piece of code marked with a custom name that the markerPtr handle has defined. |
| [BeginSampleWithMetadata](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.BeginSampleWithMetadata.md) | Starts profiling a piece of code marked with a custom name that the markerPtr handle and metadata parameters has defined. |
| [CreateFlow](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CreateFlow.md) | Create a new Profiler flow identifier. |
| [CreateMarker](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CreateMarker.md) | Constructs a new Profiler marker handle for code instrumentation. |
| [EndSample](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.EndSample.md) | End profiling a piece of code marked with a custom name defined by this instance of ProfilerMarker. |
| [FlowEvent](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.FlowEvent.md) | Add flow event to a Profiler sample. |
| [GetCategoryByName](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.GetCategoryByName.md) | Gets the Profiler category identifier. |
| [GetCategoryDescription](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.GetCategoryDescription.md) | Retrieves Profiler category information such as name or color. |
| [SetMarkerMetadata](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.SetMarkerMetadata.md) | Set Profiler marker metadata name and type. |
| [SingleSampleWithMetadata](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.SingleSampleWithMetadata.md) | Creates profiling sample with a custom name that the markerPtr handle and metadata parameters has defined. |
