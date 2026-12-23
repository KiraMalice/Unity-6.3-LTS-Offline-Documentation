---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemCallstack.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemCallstack.html"
source_sha256: d1105c8a8484ec501f5ec340d6009b51ac71fc83c6734577e5d78602b6035cc0
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemCallstack

## Declaration

```csharp
public void GetItemCallstack(int id,
List<ulong> outCallstack);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |
| outCallstack | List filled with callstack pointers as a result of a method call. |

### Description

Gets the callstack associated with the specified hierarchy item.

When the callstack collection mode is enabled for certain profiler markers (such as GC.Alloc), the profiler writes the callstack to the data stream. The callstack refers to the instruction pointer stack.
Instruction pointers can be resolved into function names which you can the use to identify the sample origin in the source code.
*GetItemCallstack* retrieves the callstack as a list of pointers. Each list entry represents a function call.  
  
Use [FrameDataView.ResolveMethodInfo](Profiling.FrameDataView.ResolveMethodInfo.md) to get method name and location information for the instruction pointer.
