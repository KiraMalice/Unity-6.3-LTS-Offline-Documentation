---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView-columnSelfGpuTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView-columnSelfGpuTime.html"
source_sha256: 71065754908f0ba5e1bce20b24238c715882ad93267f7ee852c0d87b784a23cd
---

**Method group is Obsolete**

#

### Description

The amount of the time GPU spends in a call itself. The amount of time is expressed in milliseconds.

This value is calculated by summing all *columnTotalGpuTime* values for each child sample and subtracting the result from *columnTotalGpuTime*.
