---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.html"
source_sha256: ef786db203ae2aba47628c8cd9b6d3de1e175b942956b158c20dea6085913186
---

# Profiler

class in
UnityEngine.Profiling

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Controls the [Profiler](../Manual/Profiler.md) from script.

You can add custom Profiler sections in your scripts with [Profiler.BeginSample](Profiling.Profiler.BeginSample.md) and [Profiler.EndSample](Profiling.Profiler.EndSample.md).  
  
On standalone platforms, you can save all profiling information to a file, which allows you to inspect it later. To do this, you must specify a [Profiler.logFile](Profiling.Profiler-logFile.md) and set both [Profiler.enabled](Profiling.Profiler-enabled.md) and [Profiler.enableBinaryLog](Profiling.Profiler-enableBinaryLog.md) to `true`.  
  
Because use of the Profiler negatively affects the performance of your app, most of the Profiler API functionality is only available when you enable the `Development Build`. Therefore, you must enable `Developer Build` if you want to use profiler API methods in your built app. Disabling `Development Build` makes your app run faster, but prevents you from using most of the Profiler API methods.  
  
The exception to this are the Profiler API methods relating to memory usage. Because Unity manages most of its system memory at run-time, it can provide that information with no performance penalty; therefore these methods are available even if you don't enable `Development Build`. This applies to all memory-related Profiler API methods except [Profiler.GetAllocatedMemoryForGraphicsDriver](Profiling.Profiler.GetAllocatedMemoryForGraphicsDriver.md) and [Profiler.GetRuntimeMemorySizeLong](Profiling.Profiler.GetRuntimeMemorySizeLong.md), since they require extra profiling data only available in development builds.

### Static Properties

| Property | Description |
| --- | --- |
| [areaCount](Profiling.Profiler-areaCount.md) | The number of Profiler Areas that you can profile. |
| [enableAllocationCallstacks](Profiling.Profiler-enableAllocationCallstacks.md) | Enables the recording of callstacks for managed allocations. |
| [enableBinaryLog](Profiling.Profiler-enableBinaryLog.md) | Enables the logging of profiling data to a file. |
| [enabled](Profiling.Profiler-enabled.md) | Enables the Profiler. |
| [logFile](Profiling.Profiler-logFile.md) | Specifies the file to use when writing profiling data. |
| [maxUsedMemory](Profiling.Profiler-maxUsedMemory.md) | Sets the maximum amount of memory that Profiler uses for buffering data. This property is expressed in bytes. |
| [usedHeapSizeLong](Profiling.Profiler-usedHeapSizeLong.md) | Returns the number of bytes that Unity has allocated. This does not include bytes allocated by external libraries or drivers. |

### Static Methods

| Method | Description |
| --- | --- |
| [AddFramesFromFile](Profiling.Profiler.AddFramesFromFile.md) | Displays the recorded profile data in the profiler. |
| [BeginSample](Profiling.Profiler.BeginSample.md) | Begin profiling a piece of code with a custom label. |
| [BeginThreadProfiling](Profiling.Profiler.BeginThreadProfiling.md) | Enables profiling on the thread from which you call this method. |
| [EmitFrameMetaData](Profiling.Profiler.EmitFrameMetaData.md) | Write metadata associated with the current frame to the Profiler stream. |
| [EmitSessionMetaData](Profiling.Profiler.EmitSessionMetaData.md) | Write metadata associated with the whole Profiler session capture. |
| [EndSample](Profiling.Profiler.EndSample.md) | Ends the current profiling sample. |
| [EndThreadProfiling](Profiling.Profiler.EndThreadProfiling.md) | Frees the internal resources used by the Profiler for the thread. |
| [GetAllCategories](Profiling.Profiler.GetAllCategories.md) | Returns all ProfilerCategory registered in Profiler. |
| [GetAllocatedMemoryForGraphicsDriver](Profiling.Profiler.GetAllocatedMemoryForGraphicsDriver.md) | Returns the estimated amount of allocated memory for the graphics driver, in bytes. |
| [GetAreaEnabled](Profiling.Profiler.GetAreaEnabled.md) | Returns whether or not a given ProfilerArea is currently enabled. |
| [GetCategoriesCount](Profiling.Profiler.GetCategoriesCount.md) | Returns number of ProfilerCategory registered in Profiler. |
| [GetMonoHeapSizeLong](Profiling.Profiler.GetMonoHeapSizeLong.md) | Returns the size of the reserved space for managed-memory. |
| [GetMonoUsedSizeLong](Profiling.Profiler.GetMonoUsedSizeLong.md) | Gets the allocated managed memory for live objects and non-collected objects. |
| [GetRuntimeMemorySizeLong](Profiling.Profiler.GetRuntimeMemorySizeLong.md) | Gathers the native-memory used by a Unity object. |
| [GetTempAllocatorSize](Profiling.Profiler.GetTempAllocatorSize.md) | Returns the size of the temp allocator. |
| [GetTotalAllocatedMemoryLong](Profiling.Profiler.GetTotalAllocatedMemoryLong.md) | The total memory allocated by the internal allocators in Unity. Unity reserves large pools of memory from the system; this includes double the required memory for textures because Unity keeps a copy of each texture on both the CPU and GPU. This function returns the amount of used memory in those pools. |
| [GetTotalFragmentationInfo](Profiling.Profiler.GetTotalFragmentationInfo.md) | Returns heap memory fragmentation information. |
| [GetTotalReservedMemoryLong](Profiling.Profiler.GetTotalReservedMemoryLong.md) | The total memory Unity has reserved. |
| [GetTotalUnusedReservedMemoryLong](Profiling.Profiler.GetTotalUnusedReservedMemoryLong.md) | Unity allocates memory in pools for usage when unity needs to allocate memory. This function returns the amount of unused memory in these pools. |
| [IsCategoryEnabled](Profiling.Profiler.IsCategoryEnabled.md) | Returns whether or not a given ProfilerCategory is currently enabled. |
| [SetAreaEnabled](Profiling.Profiler.SetAreaEnabled.md) | Enable or disable a given ProfilerArea. |
| [SetCategoryEnabled](Profiling.Profiler.SetCategoryEnabled.md) | Enable or disable a given ProfilerCategory. |
| [SetScreenshotCaptureFrameInterval](Profiling.Profiler.SetScreenshotCaptureFrameInterval.md) | Alter the rate that the Profiler takes a new screenshot for capture list thumbnails. |
| [SetTempAllocatorRequestedSize](Profiling.Profiler.SetTempAllocatorRequestedSize.md) | Sets the size of the temp allocator. |
