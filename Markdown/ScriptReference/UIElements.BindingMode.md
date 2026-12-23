---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BindingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BindingMode.html"
source_sha256: bdfd390cf268c025cd8e2087936a8e51b3d693dddb084b13754b307167cfdf90
---

# BindingMode

enumeration

## Declaration

```csharp

```

### Description

Binding mode to control how a binding is updated.

To let the data binding system know that the value in the UI changed, use VisualElement.NotifyPropertyChanged.

### Properties

| Property | Description |
| --- | --- |
| [TwoWay](UIElements.BindingMode.TwoWay.md) | Changes on the data source will be replicated in the UI. Changes on the UI will be replicated to the data source. |
| [ToSource](UIElements.BindingMode.ToSource.md) | Changes will only be replicated from the UI to the data source for this binding. |
| [ToTarget](UIElements.BindingMode.ToTarget.md) | Changes will only be replicated from the source to the UI for this binding. |
| [ToTargetOnce](UIElements.BindingMode.ToTargetOnce.md) | Changes will only be replicated once, from the source to the UI. This binding will be ignored on subsequent updates. |
