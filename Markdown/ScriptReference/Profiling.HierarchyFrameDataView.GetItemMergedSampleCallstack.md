---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSampleCallstack.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSampleCallstack.html"
source_sha256: b90ca2bcd8b5988091071c885cd9ac6bab76a1540c3297c721dd56389acb5d92
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemMergedSampleCallstack

## Declaration

```csharp
public void GetItemMergedSampleCallstack(int id,
int sampleIndex,
List<ulong> outCallstack);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Merged sample index. |
| id | Hierarchy item identifier. |
| outCallstack | List filled with callstack pointers as a result of a method call. |

### Description

Gets the callstack associated with the specified hierarchy item.

When the callstack collection mode is enabled for certain profiler markers (such as GC.Alloc), the profiler writes the callstack to the data stream. The callstack refers to the instruction pointer stack.
Instruction pointers can be resolved into function names which you can the use to identify the sample origin in the source code.
*GetItemCallstack* retrieves the callstack as a list of pointers. Each list entry represents a function call.  
  
Use [FrameDataView.ResolveMethodInfo](Profiling.FrameDataView.ResolveMethodInfo.md) to get funtion name and location information for the instruction pointer.
