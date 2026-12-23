---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView-columnGcMemory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView-columnGcMemory.html"
source_sha256: 4363b708e72e0c4d4cc3c95d8e0c672ed315a55b13f5231dfcfcd44cf65edc80
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).columnGcMemory

## Declaration

```csharp
public static int columnGcMemory;
```

### Description

The amount of managed allocations within a sample.

The amount of managed allocations within a sample. In inverted mode this represents the total allocations this sample stack contributes to the root function allocations. Managed allocations are subject to garbage collection.
