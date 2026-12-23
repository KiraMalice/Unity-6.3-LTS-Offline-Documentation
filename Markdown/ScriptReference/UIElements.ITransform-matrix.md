---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ITransform-matrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ITransform-matrix.html"
source_sha256: 3820d40c96174ac0fde7d368fd0f51f5b8afb5011b0ddd23cda1e61496b6e817
---

# [ITransform](UIElements.ITransform.md).matrix

## Declaration

```csharp
public Matrix4x4 matrix;
```

### Description

Transformation matrix calculated from the position, rotation and scale of the transform (Read Only).

This matrix does not include the layout offset of the VisualElement, just the resolvedStyle.translate value. You will have to take the layout offset into account when using this matrix for useful results
