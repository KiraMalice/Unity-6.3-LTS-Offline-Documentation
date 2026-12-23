---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.ShortcutBindingChangedEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.ShortcutBindingChangedEventArgs.html"
source_sha256: ee20034467c066f9e1180357587b039c274626daf6c671badd2906c806c27ee9
---

# ShortcutBindingChangedEventArgs

struct in
UnityEditor.ShortcutManagement

## Declaration

```csharp

```

### Description

Provides data for the [IShortcutManager.shortcutBindingChanged](ShortcutManagement.IShortcutManager-shortcutBindingChanged.md) event.

### Properties

| Property | Description |
| --- | --- |
| [newBinding](ShortcutManagement.ShortcutBindingChangedEventArgs-newBinding.md) | The new binding for the shortcut that had its binding changed. |
| [oldBinding](ShortcutManagement.ShortcutBindingChangedEventArgs-oldBinding.md) | The old binding for the shortcut that had its binding changed. |
| [shortcutId](ShortcutManagement.ShortcutBindingChangedEventArgs-shortcutId.md) | The ID of the shortcut that had its binding changed. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ShortcutBindingChangedEventArgs](ShortcutManagement.ShortcutBindingChangedEventArgs-ctor.md) | Initializes a new instance of the ShortcutBindingChangedEventArgs struct using the specified shortcut ID, old binding, and new binding. |
