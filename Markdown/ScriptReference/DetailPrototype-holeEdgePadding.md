---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DetailPrototype-holeEdgePadding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DetailPrototype-holeEdgePadding.html"
source_sha256: b7b38ca045f326a6d491e86c83295c8f2695fef01b0104005988251de8dd0d3a
---

# [DetailPrototype](DetailPrototype.md).holeEdgePadding

## Declaration

```csharp
public float holeEdgePadding;
```

### Description

Controls how far away detail objects are from the edge of the hole area.

Specify a non-negative value, which is a scale of the detail mesh's width in world space. ([DetailRenderMode.GrassBillboard](DetailRenderMode.GrassBillboard.md) details have a width of 1.) Unity multiplies this value by the detail mesh's width, and uses the result to determine the radius of a circular area around detail objects, which it then applies for testing against holes.
