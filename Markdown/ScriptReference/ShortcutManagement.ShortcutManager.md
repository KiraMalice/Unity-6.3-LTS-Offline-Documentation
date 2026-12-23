---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.ShortcutManager.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.ShortcutManager.html"
source_sha256: 72413a5498aca8023f65db1176a87f83524536d44234842b6b661a272ce21634
---

# ShortcutManager

class in
UnityEditor.ShortcutManagement

## Declaration

```csharp

```

### Description

Provides access to an instance of [IShortcutManager](ShortcutManagement.IShortcutManager.md) for managing shortcuts.

### Static Properties

| Property | Description |
| --- | --- |
| [defaultProfileId](ShortcutManagement.ShortcutManager-defaultProfileId.md) | A constant defining the ID of the default shortcut profile. See the documentation for the IShortcutManager.activeProfileId property. |
| [instance](ShortcutManagement.ShortcutManager-instance.md) | An instance of the IShortcutManager interface used for managing shortcuts in the editor. |

### Static Methods

| Method | Description |
| --- | --- |
| [RegisterContext](ShortcutManagement.ShortcutManager.RegisterContext.md) | Registers a IShortcutContext as a custom context used to filter shortcuts. |
| [RegisterTag](ShortcutManagement.ShortcutManager.RegisterTag.md) | Registers the tag as a custom context used to filter shortcuts after a window context is determined. |
| [UnregisterContext](ShortcutManagement.ShortcutManager.UnregisterContext.md) | Removes a IShortcutContext from the shortcut context list. |
| [UnregisterTag](ShortcutManagement.ShortcutManager.UnregisterTag.md) | Removes a tag from the custom context list. |
