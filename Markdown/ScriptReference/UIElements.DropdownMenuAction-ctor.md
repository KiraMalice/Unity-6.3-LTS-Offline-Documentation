---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DropdownMenuAction-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DropdownMenuAction-ctor.html"
source_sha256: ac937402aef6d514fa3cbe3b05fccebfff6adf06918b9c3e51a79e8328441fe5
---

# DropdownMenuAction Constructor

## Declaration

```csharp
public DropdownMenuAction(string actionName,
Action<DropdownMenuAction> actionCallback,
Func<DropdownMenuAction,Status> actionStatusCallback,
object userData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| actionName | The path and name of the menu item. Use the path, delimited by forward slashes ('/'), to place the menu item within a submenu. |
| actionCallback | The action to execute when the menu item is selected. |
| actionStatusCallback | The function called to determine if the menu item is enabled. |
| userData | The object to store in the `userData` property. |

### Description

Initializes a menu action with specified parameters.
