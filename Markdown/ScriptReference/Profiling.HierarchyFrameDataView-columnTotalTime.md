---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView-columnTotalTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView-columnTotalTime.html"
source_sha256: 6e019ae73c24f10671619fd3773cb1dfea7d7c4cd00dc43193947b315058649b
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).columnTotalTime

## Declaration

```csharp
public static int columnTotalTime;
```

### Description

The CPU time in milliseconds that Unity spends in a sample, including the time from child samples.

**Note:** If [inverted mode](Profiling.HierarchyFrameDataView.ViewModes.InvertHierarchy.md) is active, for non-root items, this value represents the part of their parent's `columnTotalTime` that their sample stacks contain.
