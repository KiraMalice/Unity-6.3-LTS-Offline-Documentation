---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DataBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DataBinding.html"
source_sha256: 47d01ea377dbaee3eb1a809a7ed382fafdd26743ef1c39c06f3547118f958fba
---

# DataBinding

class in
UnityEngine.UIElements

/

Inherits from:[UIElements.Binding](UIElements.Binding.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

  

Implements interfaces:[IDataSourceProvider](UIElements.IDataSourceProvider.md)

## Declaration

```csharp

```

### Description

Binding type that enables data synchronization between a property of a data source and a property of a [VisualElement](UIElements.VisualElement.md).

### Properties

| Property | Description |
| --- | --- |
| [bindingMode](UIElements.DataBinding-bindingMode.md) | Controls how this binding should be updated. The default value is BindingMode.TwoWay. |
| [dataSource](UIElements.DataBinding-dataSource.md) | Object that serves as a local source for the binding, and is particularly useful when the data source is not part of the UI hierarchy, such as a static localization table. If this object is null, the binding resolves the data source using its normal resolution method. |
| [dataSourcePath](UIElements.DataBinding-dataSourcePath.md) | Path from the data source to the value. |
| [dataSourceType](UIElements.DataBinding-dataSourceType.md) | The possible data source types that can be assigned to the binding. |
| [sourceToUiConverters](UIElements.DataBinding-sourceToUiConverters.md) | Returns the ConverterGroup used when trying to convert data from the data source to a UI property. |
| [uiToSourceConverters](UIElements.DataBinding-uiToSourceConverters.md) | Returns the ConverterGroup used when trying to convert data from a UI property back to the data source. |

### Constructors

| Constructor | Description |
| --- | --- |
| [DataBinding](UIElements.DataBinding-ctor.md) | Initializes and returns an instance of DataBinding. |

### Public Methods

| Method | Description |
| --- | --- |
| [ApplyConverterGroupToSource](UIElements.DataBinding.ApplyConverterGroupToSource.md) | Applies a ConverterGroup to this binding that will be used when converting data between a UI control to a data source. |
| [ApplyConverterGroupToUI](UIElements.DataBinding.ApplyConverterGroupToUI.md) | Applies a ConverterGroup to this binding that will be used when converting data between a data source to a UI control. |
| [UpdateSource](UIElements.DataBinding.UpdateSource.md) | Callback called to allow derived classes to update the data source with the resolved value when a change from the UI is detected. |
| [UpdateUI](UIElements.DataBinding.UpdateUI.md) | Callback called to allow derived classes to update the UI with the resolved value from the data source. |

### Inherited Members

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
