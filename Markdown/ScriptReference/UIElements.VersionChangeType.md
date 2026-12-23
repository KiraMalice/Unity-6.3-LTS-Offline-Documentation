---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VersionChangeType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VersionChangeType.html"
source_sha256: 56934dfe7521b1bbacc4bd900ca99452185f837a0e27bd84d11a5124ab6246f5
---

# VersionChangeType

enumeration

## Declaration

```csharp

```

### Description

Value used to signify some changes in the VisualElement

### Properties

| Property | Description |
| --- | --- |
| [Bindings](UIElements.VersionChangeType.Bindings.md) | Some data was bound |
| [ViewData](UIElements.VersionChangeType.ViewData.md) | persistent data ready |
| [Hierarchy](UIElements.VersionChangeType.Hierarchy.md) | changes to hierarchy |
| [Layout](UIElements.VersionChangeType.Layout.md) | changes to properties that may have an impact on layout |
| [StyleSheet](UIElements.VersionChangeType.StyleSheet.md) | changes to StyleSheet, USS class |
| [Styles](UIElements.VersionChangeType.Styles.md) | changes to styles |
| [Overflow](UIElements.VersionChangeType.Overflow.md) | changes to the overflow |
| [BorderRadius](UIElements.VersionChangeType.BorderRadius.md) | changes to the border radis |
| [BorderWidth](UIElements.VersionChangeType.BorderWidth.md) | changes to the border width |
| [Transform](UIElements.VersionChangeType.Transform.md) | changes that may impact the world transform (e.g. laid out position, local transform) |
| [Size](UIElements.VersionChangeType.Size.md) | changes to the size of the element after layout has been performed, without taking the local transform into account |
| [Repaint](UIElements.VersionChangeType.Repaint.md) | The visuals of the element have changed |
| [Opacity](UIElements.VersionChangeType.Opacity.md) | The opacity of the element have changed |
| [Color](UIElements.VersionChangeType.Color.md) | Some color of the element has changed (background-color, border-color, etc.) |
| [RenderHints](UIElements.VersionChangeType.RenderHints.md) | Some render hints were changed |
| [TransitionProperty](UIElements.VersionChangeType.TransitionProperty.md) | The 'transition-property' style of the element has changed (impacts cancelling of ongoing style transitions) |
| [EventCallbackCategories](UIElements.VersionChangeType.EventCallbackCategories.md) | The combined registered callbacks' EventCategory values has changed |
| [DisableRendering](UIElements.VersionChangeType.DisableRendering.md) | The DisableRendering flag has changed |
| [BindingRegistration](UIElements.VersionChangeType.BindingRegistration.md) | Add or remove a binding was requested |
| [DataSource](UIElements.VersionChangeType.DataSource.md) | The data source of the element was changed |
| [Picking](UIElements.VersionChangeType.Picking.md) | Some property changed that potentially invalidates cached Picking results |
