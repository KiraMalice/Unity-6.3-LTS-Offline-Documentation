---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager.RebindShortcut.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager.RebindShortcut.html"
source_sha256: bdc79b91fbff07ca98fe55f801dd41942e038416738b031446391f903bf58868
---

# [IShortcutManager](ShortcutManagement.IShortcutManager.md).RebindShortcut

## Declaration

```csharp
public void RebindShortcut(string shortcutId,
ShortcutManagement.ShortcutBinding binding);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shortcutId | ID of shortcut to rebind. |
| binding | New binding of shortcut. |

### Description

Rebinds the shortcut for the given shortcut ID to the given binding in the active profile.

Creates a new (or modifies the existing) binding override for the given shortcut ID on the active profile.  
  
Throws `ArgumentNullException` if `shortcutId` is null. Throws `ArgumentException` if `shortcutId` is not available, i.e. when [GetAvailableShortcutIds](ShortcutManagement.IShortcutManager.GetAvailableShortcutIds.md) does not contain `shortcutId`. Throws `InvalidOperationException` if the active profile is read-only, i.e. when [IsReadOnlyProfile](ShortcutManagement.IShortcutManager.IsReadOnlyProfile.md) returns `true` for [activeProfileId](ShortcutManagement.IShortcutManager-activeProfileId.md).
