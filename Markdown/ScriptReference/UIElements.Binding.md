---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Binding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Binding.html"
source_sha256: b2c5763d7257e724c5a3a84d6d4e89874b704a19aab8f7f6ad722c7dbadf8c88
---

# Binding

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Base class for defining a binding.

### Properties

| Property | Description |
| --- | --- |
| [isDirty](UIElements.Binding-isDirty.md) | When set to true, the binding instance updates during the next update cycle. When set to false, the binding instance updates only if a change is detected. |
| [updateTrigger](UIElements.Binding-updateTrigger.md) | When set to BindingUpdateTrigger.EveryUpdate, the binding instance updates in every update, regardless of the data source version. |

### Public Methods

| Method | Description |
| --- | --- |
| [MarkDirty](UIElements.Binding.MarkDirty.md) | Notifies the binding system to process this binding. |
| [OnActivated](UIElements.Binding.OnActivated.md) | Called when the binding becomes active for a specific VisualElement. |
| [OnDataSourceChanged](UIElements.Binding.OnDataSourceChanged.md) | Called when the resolved data source of a binding changes. |
| [OnDeactivated](UIElements.Binding.OnDeactivated.md) | Called when the binding is no longer active for a specific VisualElement. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetGlobalLogLevel](UIElements.Binding.GetGlobalLogLevel.md) | Gets the global log level for all binding failures. |
| [GetPanelLogLevel](UIElements.Binding.GetPanelLogLevel.md) | Gets the log level for binding failures on a panel. |
| [ResetPanelLogLevel](UIElements.Binding.ResetPanelLogLevel.md) | Resets the log level for binding failures on a panel to use the global setting. |
| [SetGlobalLogLevel](UIElements.Binding.SetGlobalLogLevel.md) | Sets the log level for all binding failures. |
| [SetPanelLogLevel](UIElements.Binding.SetPanelLogLevel.md) | Sets the log level for binding failures on a panel. |
