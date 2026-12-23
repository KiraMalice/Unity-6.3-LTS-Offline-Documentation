---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.ShortcutBindingChangedEventArgs-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.ShortcutBindingChangedEventArgs-ctor.html"
source_sha256: 55208ea3674f8f4452e6c4db594e8b2226702afcd134cc45271cda23441e0e6c
---

# ShortcutBindingChangedEventArgs Constructor

## Declaration

```csharp
public ShortcutBindingChangedEventArgs(string shortcutId,
ShortcutManagement.ShortcutBinding oldBinding,
ShortcutManagement.ShortcutBinding newBinding);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shortcutId | The ID of the shortcut that had its binding changed. |
| oldBinding | The old binding of the shortcut that had its binding changed. |
| newBinding | The new binding of the shortcut that had its binding changed. |

### Description

Initializes a new instance of the [ShortcutBindingChangedEventArgs](ShortcutManagement.ShortcutBindingChangedEventArgs.md) struct using the specified shortcut ID, old binding, and new binding.
