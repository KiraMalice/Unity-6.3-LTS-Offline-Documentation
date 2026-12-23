---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectTransform-sizeDelta.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectTransform-sizeDelta.html"
source_sha256: fdb7f87bc4500c6454489e03fb1f32b0f2b480f2d518d51ab1b1f81a2d5602d6
---

# [RectTransform](RectTransform.md).sizeDelta

## Declaration

```csharp
public Vector2 sizeDelta;
```

### Description

The size of this RectTransform relative to the distances between the anchors.

If the anchors are together, sizeDelta is the same as size. If the anchors are in each of the four corners of the parent, the sizeDelta is how much bigger or smaller the rectangle is compared to its parent.
