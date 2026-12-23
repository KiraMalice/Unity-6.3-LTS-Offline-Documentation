---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Focusable-tabIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Focusable-tabIndex.html"
source_sha256: 02dd5284ed522a12bd1e9e44f7ff234f2bdbfdaea9cd36e59d15fc9ed6c39f6c
---

# [Focusable](UIElements.Focusable.md).tabIndex

## Declaration

```csharp
public int tabIndex;
```

### Description

An integer used to sort focusable elements in the focus ring. Must be greater than or equal to zero.

Setting the `tabIndex` value to less than `0` (for example, `−1`) removes the element from the focus ring and tab navigation.
