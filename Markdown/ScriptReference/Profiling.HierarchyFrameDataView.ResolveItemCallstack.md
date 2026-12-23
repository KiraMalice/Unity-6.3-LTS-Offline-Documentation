---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.ResolveItemCallstack.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.ResolveItemCallstack.html"
source_sha256: 270d64b8070feedd4cb4788f3b2ff25269324eb26ad5a5eb2d78f2366f55ab4c
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).ResolveItemCallstack

## Declaration

```csharp
public string ResolveItemCallstack(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |

### Returns

**string**
Returns the callstack associated with the hierarchy item. Returns an empty string if the callstack is empty or if the method is unsuccessful.

### Description

Gets the callstack associated with the specified hierarchy item.

When the callstack collection mode is enabled for certain profiler markers (such as GC.Alloc), the profiler writes the callstack to the data stream. The callstack refers to the instruction pointer stack.
Instruction pointers can be resolved into function names which you can the use to identify the sample origin in the source code.
*ResolveItemCallstack* retrieves the callstack as a string. Each line represents a function call.  
  
**Note:**  
A callstack can only be resolved when profiling in the Editor. Note that a domain reload could invalidate a managed callstack. For example, when two subsequent EnterPlaymode scripts reload.  
  
Additional resources: [HierarchyFrameDataView.ResolveItemMergedSampleCallstack](Profiling.HierarchyFrameDataView.ResolveItemMergedSampleCallstack.md).
