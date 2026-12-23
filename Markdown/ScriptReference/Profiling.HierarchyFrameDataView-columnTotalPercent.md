---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView-columnTotalPercent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView-columnTotalPercent.html"
source_sha256: b744e9a1b9ae983cb0d871650c58ec6daa08621dbeeee8a8676337deb5fee75a
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).columnTotalPercent

## Declaration

```csharp
public static int columnTotalPercent;
```

### Description

The percentage of the CPU time Unity spends in a sample, including the time from child samples.

The percentage is calculated from the [columnTotalTime](Profiling.HierarchyFrameDataView-columnTotalTime.md) value of the sample divided by the CPU frame time.
