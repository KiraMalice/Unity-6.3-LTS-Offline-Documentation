---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gradient.SetAlphaKeys.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gradient.SetAlphaKeys.html"
source_sha256: 33fb74337e1a4c79441603cc1957ffaff8924b62c03543a3540d228c768ea413
---

# [Gradient](Gradient.md).SetAlphaKeys

## Declaration

```csharp
public void SetAlphaKeys(ReadOnlySpan<GradientAlphaKey> keys);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keys | Array of alpha keys. |

### Description

Setup gradient with an array of alpha keys.

Note that the alpha keys will be automatically sorted by time value and that it is ensured to always have a minimum of 2 alpha keys.
