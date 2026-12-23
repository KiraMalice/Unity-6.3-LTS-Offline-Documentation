---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.AdditionalBakeDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.AdditionalBakeDelegate.html"
source_sha256: a4352d18628a354953630fb94448f84e1bbe10b07e2fafb10e5a5e513662efad
---

# [Lightmapping](Lightmapping.md).AdditionalBakeDelegate

## Declaration

```csharp
public delegate void AdditionalBakeDelegate(ref float progress,
ref bool done);
```

### Parameters

| Parameter | Description |
| --- | --- |
| progress | The progress of the additional baking stage (0.0-1.0). This progress will be displayed in the progress bar. |
| done | Wether the additional bake is done. Set this to true to unlock the baking pipeline. |

### Description

Delegate called at the last stage of the baking pipeline.
