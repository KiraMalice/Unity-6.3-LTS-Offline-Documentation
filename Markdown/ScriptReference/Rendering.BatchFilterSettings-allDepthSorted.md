---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchFilterSettings-allDepthSorted.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchFilterSettings-allDepthSorted.html"
source_sha256: b1ea27bbcbe65d8668043988f1aefda84aaf417243da7e09f6669eba3c6169fa
---

# [BatchFilterSettings](Rendering.BatchFilterSettings.md).allDepthSorted

## Declaration

```csharp
public bool allDepthSorted;
```

### Description

Indicates whether all draw commands in the current draw range have the [BatchDrawCommandFlags.HasSortingPosition](Rendering.BatchDrawCommandFlags.HasSortingPosition.md) flag set.

Set this to `true` if all the draw commands have the flag set, and `false` otherwise. As an optimization, Unity can efficiently skip the rendering of the entire draw range when this is true and the render pass is not depth sorted. Otherwise, Unity must check every draw command inside the range separately for the flag.
