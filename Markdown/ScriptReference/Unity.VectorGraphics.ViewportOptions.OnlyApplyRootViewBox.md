---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.ViewportOptions.OnlyApplyRootViewBox.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.ViewportOptions.OnlyApplyRootViewBox.html"
source_sha256: 999922b1e68072a3d780aa653447047091a26094e9305750f5ebe022cf3e5ad1
---

# [ViewportOptions](Unity.VectorGraphics.ViewportOptions.md).OnlyApplyRootViewBox

## Declaration

```csharp

```

### Description

Applies the root view-box defined in the SVG document (if any).

This option will rescale the SVG asset to a unit size if a view-box is defined in the SVG document.
If no view-box is defined, this option will have the same behavior as `DontPreserve`.
It has limited use and is only available for legacy reasons.
