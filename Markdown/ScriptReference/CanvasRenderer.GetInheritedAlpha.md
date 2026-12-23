---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CanvasRenderer.GetInheritedAlpha.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CanvasRenderer.GetInheritedAlpha.html"
source_sha256: d031f07fa4078675151e66d410e314cf74eb9be93f3b61eb4b18bbac858306f9
---

# [CanvasRenderer](CanvasRenderer.md).GetInheritedAlpha

## Declaration

```csharp
public float GetInheritedAlpha();
```

### Returns

**float**
The calculated inherited alpha.

### Description

Get the final inherited alpha calculated by including all the parent alphas from included parent CanvasGroups.

Alpha is calculated by getting the alpha from all parent CanvasGroups (if GetIgnoreParentGroups is false) and multiplying the original alpha.
