---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement-usageHints.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement-usageHints.html"
source_sha256: cdfb5958e31b3edc737385389dd8a88b327835a584c342ed3cd395f5a8d5903d
---

# [VisualElement](UIElements.VisualElement.md).usageHints

## Declaration

```csharp
public UIElements.UsageHints usageHints;
```

### Description

A combination of hint values that specify high-level intended usage patterns for the [VisualElement](UIElements.VisualElement.md).
This property can only be set when the [VisualElement](UIElements.VisualElement.md) is not yet part of a Panel. Once part of a Panel, this property becomes effectively read-only, and attempts to change it will throw an exception.
The specification of proper [UsageHints](UIElements.UsageHints.md) drives the system to make better decisions on how to process or accelerate certain operations based on the anticipated usage pattern.
Note that those hints do not affect behavioral or visual results, but only affect the overall performance of the panel and the elements within.
It's advised to always consider specifying the proper [UsageHints](UIElements.UsageHints.md), but keep in mind that some [UsageHints](UIElements.UsageHints.md) might be internally ignored under certain conditions (e.g. due to hardware limitations on the target platform).
