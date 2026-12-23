---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gradient.SetKeys.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gradient.SetKeys.html"
source_sha256: 3cef8e9885fe8a4681bbba47344a327fa9adc425afb488b935fe4faa2e04808f
---

# [Gradient](Gradient.md).SetKeys

## Declaration

```csharp
public void SetKeys(ReadOnlySpan<GradientColorKey> colorKeys,
ReadOnlySpan<GradientAlphaKey> alphaKeys);
```

## Declaration

```csharp
public void SetKeys(GradientColorKey[] colorKeys,
GradientAlphaKey[] alphaKeys);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colorKeys | Color keys of the gradient (maximum 8 color keys). |
| alphaKeys | Alpha keys of the gradient (maximum 8 alpha keys). |

### Description

Setup Gradient with an array of color keys and alpha keys.

Note that the alpha and colors keys will be automatically sorted by time value and that it is ensured to always have a minimum of 2 color keys and 2 alpha keys.
