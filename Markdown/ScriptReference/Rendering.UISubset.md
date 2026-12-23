---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.UISubset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.UISubset.html"
source_sha256: d30e0c82cb0db52df4c924858b4359c9ec7ba1d473030af26f78f60949721bda
---

# UISubset

enumeration

## Declaration

```csharp

```

### Description

Bit mask that specifies which UI subset to render when calling [ScriptableRenderContext.CreateUIOverlayRendererList](Rendering.ScriptableRenderContext.CreateUIOverlayRendererList.md). For any frame, UI subsets must be rendered in the following order: UIToolkit\_UGUI, LowLevel.

### Properties

| Property | Description |
| --- | --- |
| [UIToolkit\_UGUI](Rendering.UISubset.UIToolkit_UGUI.md) | Specifies UI Toolkit and UGUI subset. |
| [LowLevel](Rendering.UISubset.LowLevel.md) | Specifies native low level UI subset (IMGUI and software cursor). |
| [All](Rendering.UISubset.All.md) | Specifies all UI subsets. |
