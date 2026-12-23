---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement-worldTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement-worldTransform.html"
source_sha256: 7b433b3aeaea409bdb1922fd0f59c86548cc5bc3c141f7dd3172abdd9b3c788d
---

# [VisualElement](UIElements.VisualElement.md).worldTransform

## Declaration

```csharp
public Matrix4x4 worldTransform;
```

### Description

Returns a matrix that cumulates the following transformations (in order):

- Local scaling
- Local rotation
- Local translation
- Layout translation
- Parent `worldTransform` (recursive definition - consider the identity matrix when there's no parent)

Multiplying the `layout` rect by this matrix is incorrect because it already contains the translation.
