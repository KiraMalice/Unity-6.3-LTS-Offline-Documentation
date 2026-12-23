---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseVerticalCollectionView-itemAlternativeBackgroundUssClassName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseVerticalCollectionView-itemAlternativeBackgroundUssClassName.html"
source_sha256: 4e7f29eabd3891991e779b0c8b7bd3174ed0030e185966c94cf03986381bdc12
---

# [BaseVerticalCollectionView](UIElements.BaseVerticalCollectionView.md).itemAlternativeBackgroundUssClassName

## Declaration

```csharp
public static string itemAlternativeBackgroundUssClassName;
```

### Description

The USS class name for odd rows in the BaseVerticalCollectionView.

Unity adds this USS class to every odd-numbered item in the BaseVerticalCollectionView when the
[BaseVerticalCollectionView.showAlternatingRowBackgrounds](UIElements.BaseVerticalCollectionView-showAlternatingRowBackgrounds.md) property is set to `ContentOnly` or `All`.
When the `showAlternatingRowBackgrounds` property is set to either of those values, odd-numbered items
are displayed with a different background color than even-numbered items. This USS class is used to differentiate
odd-numbered items from even-numbered items. When the `showAlternatingRowBackgrounds` property is set to
`None`, the USS class is not added, and any styling or behavior that relies on it's invalidated.
