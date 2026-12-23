---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView-columnSelfTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView-columnSelfTime.html"
source_sha256: bf7a7c55faaf27d27d404d94f0c162984e71d4d19e2c9841a2dcf060e7909b07
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).columnSelfTime

## Declaration

```csharp
public static int columnSelfTime;
```

### Description

The CPU time in milliseconds that Unity spends in a sample itself, excluding the time from child samples.

This value is the [columnTotalTime](Profiling.HierarchyFrameDataView-columnTotalTime.md) value of the sample minus the [columnTotalTime](Profiling.HierarchyFrameDataView-columnTotalTime.md) values of child samples.  
  
**Note:** If [inverted mode](Profiling.HierarchyFrameDataView.ViewModes.InvertHierarchy.md) is active, for non-root items, this value represents the part of their parent's `columnSelfTime` that their sample stacks contain.
