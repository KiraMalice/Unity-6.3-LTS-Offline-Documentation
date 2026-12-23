---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PanelExtensions.CreateMenu.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PanelExtensions.CreateMenu.html"
source_sha256: de00554b68ecb46a7484f199df263d9f8e884461782c575f53f5e7c9a361bc97
---

# [PanelExtensions](UIElements.PanelExtensions.md).CreateMenu

## Declaration

```csharp
public static UIElements.AbstractGenericMenu CreateMenu(UIElements.IPanel panel);
```

### Parameters

| Parameter | Description |
| --- | --- |
| panel | The panel that will create the menu. |

### Returns

**AbstractGenericMenu**
An instance of `AbstractGenericMenu`.

### Description

Creates an instance of [AbstractGenericMenu](UIElements.AbstractGenericMenu.md) that is valid at Runtime or within the Editor.

If the is an `EditorPanel`, creates a `GenericOSMenu`.
If the is a `RuntimePanel`, creates a `GenericDropdownMenu`.
