---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gradient.SetColorKeys.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gradient.SetColorKeys.html"
source_sha256: 4de7b8c4079aa84d654135e192e45a1df6a3b23cbf94f8626ea9acb1e23c8d0d
---

# [Gradient](Gradient.md).SetColorKeys

## Declaration

```csharp
public void SetColorKeys(ReadOnlySpan<GradientColorKey> keys);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keys | Array of color keys. |

### Description

Setup gradient with an array of color keys.

Note that the color keys will be automatically sorted by time value and that it is ensured to always have a minimum of 2 color keys.
