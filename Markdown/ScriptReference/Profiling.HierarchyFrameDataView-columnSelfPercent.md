---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView-columnSelfPercent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView-columnSelfPercent.html"
source_sha256: 14e5814a787a321a0e01657615c085ffde79ffbf7ce9033320cfc96f7620f3d2
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).columnSelfPercent

## Declaration

```csharp
public static int columnSelfPercent;
```

### Description

The percentage of the CPU time Unity spends in a sample itself, excluding the time from child samples.

The percentage is calculated from the [columnSelfTime](Profiling.HierarchyFrameDataView-columnSelfTime.md) value of the sample divided by the CPU frame time.
