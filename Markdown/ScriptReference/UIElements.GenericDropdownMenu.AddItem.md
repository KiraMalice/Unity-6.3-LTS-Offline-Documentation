---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.GenericDropdownMenu.AddItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.GenericDropdownMenu.AddItem.html"
source_sha256: 485c37dd041ec0363e3b83d3e6e3337b96ebb45183dd646b181bf000bc42d9bb
---

# [GenericDropdownMenu](UIElements.GenericDropdownMenu.md).AddItem

## Declaration

```csharp
public void AddItem(string itemName,
bool isChecked,
Unity.Android.Gradle.Manifest.Action action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| itemName | The text to display to the user. |
| isChecked | Indicates whether a checkmark next to the item is displayed. |
| action | The callback to invoke when the item is selected by the user. |

### Description

Adds an item to this menu using a default VisualElement.

---

## Declaration

```csharp
public void AddItem(string itemName,
bool isChecked,
Action<object> action,
object data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| itemName | The text to display to the user. |
| isChecked | Indicates whether a checkmark next to the item is displayed. |
| action | The callback to invoke when the item is selected by the user. |
| data | The object to pass to the callback as a parameter. |

### Description

Adds an item to this menu using a default VisualElement.

This overload of the method accepts an arbitrary object that's passed as a parameter to your callback.
