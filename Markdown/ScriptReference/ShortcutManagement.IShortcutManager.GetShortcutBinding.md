---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager.GetShortcutBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager.GetShortcutBinding.html"
source_sha256: 548786199a5345f1af8d84b9feedcaf1677b60facf80b5f414fd6dae9cbca15e
---

# [IShortcutManager](ShortcutManagement.IShortcutManager.md).GetShortcutBinding

## Declaration

```csharp
public ShortcutManagement.ShortcutBinding GetShortcutBinding(string shortcutId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shortcutId | ID of shortcut to retrieve binding for. |

### Returns

**ShortcutBinding**
Active binding for shortcut.

### Description

Returns the active binding for the given shortcut ID.

The return value depends on the active profile ([activeProfileId](ShortcutManagement.IShortcutManager-activeProfileId.md)). Throws `ArgumentNullException` if `shortcutId` is `null`. Throws `ArgumentException` if `shortcutId` is not available, i.e. when [GetAvailableShortcutIds](ShortcutManagement.IShortcutManager.GetAvailableShortcutIds.md) does not contain `shortcutId`.
