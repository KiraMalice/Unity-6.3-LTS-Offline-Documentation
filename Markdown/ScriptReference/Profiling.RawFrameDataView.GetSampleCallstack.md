---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleCallstack.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleCallstack.html"
source_sha256: 8cb22dc0c8d4ab53f8759023e29174fc5e0c4aa4206bb70de114e6a46bc52f67
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleCallstack

## Declaration

```csharp
public void GetSampleCallstack(int sampleIndex,
List<ulong> outCallstack);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |
| outCallstack | List filled with callstack pointers as a result of a method call. |

### Description

Gets the callstack associated with the specified sample.

When the callstack collection mode is enabled for certain profiler markers (such as GC.Alloc), the Profiler writes the callstack to the data stream. The callstack refers to the instruction pointer stack.
Instruction pointers can be resolved into function names which you can then use to identify the sample origin in the source code.
*GetSampleCallstack* retrieves the callstack as a list of pointers. Each list entry represents a function call.  
  
Use [FrameDataView.ResolveMethodInfo](Profiling.FrameDataView.ResolveMethodInfo.md) to get funtion name and location information for the instruction pointer.  
  
Additional resources: [sampleCount](Profiling.RawFrameDataView-sampleCount.md), [FrameDataView.ResolveMethodInfo](Profiling.FrameDataView.ResolveMethodInfo.md).
