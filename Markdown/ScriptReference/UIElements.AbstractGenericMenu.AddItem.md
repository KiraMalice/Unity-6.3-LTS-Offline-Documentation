---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.AbstractGenericMenu.AddItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.AbstractGenericMenu.AddItem.html"
source_sha256: 5e8336facffe9c564d4cb81bfd86c75135ddcb3ebee4a9ecd1326726e865184c
---

# [AbstractGenericMenu](UIElements.AbstractGenericMenu.md).AddItem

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

Adds an item to this menu.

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

Adds an item to this menu.
