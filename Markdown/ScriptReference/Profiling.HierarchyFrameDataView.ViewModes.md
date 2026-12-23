---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.ViewModes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.ViewModes.html"
source_sha256: 689dfbf0aadba853a21d897c9f5d6a8a52417be2d582051cdc5ea885ec34a931
---

# ViewModes

enumeration

## Declaration

```csharp

```

### Description

The ViewModes enum defines data aggregation rules.

### Properties

| Property | Description |
| --- | --- |
| [Default](Profiling.HierarchyFrameDataView.ViewModes.Default.md) | Sets the View mode to raw hierarchy which represents each sample by an individual item. |
| [MergeSamplesWithTheSameName](Profiling.HierarchyFrameDataView.ViewModes.MergeSamplesWithTheSameName.md) | Merges and aggregates samples with the same name into a single hierarchy item. |
| [HideEditorOnlySamples](Profiling.HierarchyFrameDataView.ViewModes.HideEditorOnlySamples.md) | Skips sub-hierarchies that represent Editor-only code paths. |
| [InvertHierarchy](Profiling.HierarchyFrameDataView.ViewModes.InvertHierarchy.md) | Aggregates samples with the same name and displays them in an inverted hierarchy. The children of each item are the samples that contain it. |
