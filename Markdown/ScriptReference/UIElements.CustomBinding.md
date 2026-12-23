---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.CustomBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.CustomBinding.html"
source_sha256: 160b70bd2648ad6fa7e8cab9201a4380a9d3ae951b5121b4213309091647989a
---

# CustomBinding

class in
UnityEngine.UIElements

/

Inherits from:[UIElements.Binding](UIElements.Binding.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Base class for general purpose binding extensibility.

The following example creates a custom binding that displays the current time.
You can bind it to the text field of a Label to create a clock.

```csharp
using System;
using Unity.Properties;
using UnityEngine.UIElements;

[UxmlObject]
public partial class CurrentTimeBinding : CustomBinding
{
    [UxmlAttribute]
    public string timeFormat = "HH:mm:ss";

    public CurrentTimeBinding()
    {
        updateTrigger = BindingUpdateTrigger.EveryUpdate;
    }

    protected override BindingResult Update(in BindingContext context)
    {
        var timeNow = DateTime.Now.ToString(timeFormat);
        var element = context.targetElement;
        if (ConverterGroups.TrySetValueGlobal(ref element, context.bindingId, timeNow, out var errorCode))
            return new BindingResult(BindingStatus.Success);

        // Error handling
        var bindingTypename = TypeUtility.GetTypeDisplayName(typeof(CurrentTimeBinding));
        var bindingId = $"{TypeUtility.GetTypeDisplayName(element.GetType())}.{context.bindingId}";

        return errorCode switch
        {
            VisitReturnCode.InvalidPath => new BindingResult(BindingStatus.Failure, $"{bindingTypename}: Binding id `{bindingId}` is either invalid or contains a `null` value."),
            VisitReturnCode.InvalidCast => new BindingResult(BindingStatus.Failure, $"{bindingTypename}: Invalid conversion from `string` for binding id `{bindingId}`"),
            VisitReturnCode.AccessViolation => new BindingResult(BindingStatus.Failure, $"{bindingTypename}: Trying set value for binding id `{bindingId}`, but it is read-only."),
            _ => throw new ArgumentOutOfRangeException()
        };
    }
}
```

### Public Methods

| Method | Description |
| --- | --- |
| [Update](UIElements.CustomBinding.Update.md) | Called when the binding system updates the binding. |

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
