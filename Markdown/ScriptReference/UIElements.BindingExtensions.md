---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BindingExtensions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BindingExtensions.html"
source_sha256: f8cadc15f9a55ab16de64457518f645775c24e593655c82a5bdc120e564cee7f
---

# BindingExtensions

class in
UnityEditor.UIElements

## Declaration

```csharp

```

### Description

Provides VisualElement extension methods that implement data binding between INotifyValueChanged fields and SerializedObjects.

### Static Properties

| Property | Description |
| --- | --- |
| [prefabOverrideUssClassName](UIElements.BindingExtensions-prefabOverrideUssClassName.md) | USS class added to element when in prefab override mode. |

### Static Methods

| Method | Description |
| --- | --- |
| [Bind](UIElements.BindingExtensions.Bind.md) | Binds a SerializedObject to fields in the element hierarchy. |
| [BindProperty](UIElements.BindingExtensions.BindProperty.md) | Binds a property to a field and synchronizes their values. This method finds the property using the field's binding path. |
| [TrackPropertyValue](UIElements.BindingExtensions.TrackPropertyValue.md) | Executes the callback when the property value changes. Unity checks properties for changes at regular intervals during the update loop. If no callback is specified, a SerializedPropertyChangeEvent is sent to the target element. |
| [TrackSerializedObjectValue](UIElements.BindingExtensions.TrackSerializedObjectValue.md) | Executes the callback when the property value changes. Unity checks properties for changes at regular intervals during the update loop. If no callback is specified, a SerializedPropertyChangeEvent is sent to the target element. |
| [Unbind](UIElements.BindingExtensions.Unbind.md) | Disconnects all properties bound to fields in the element's hierarchy. |
