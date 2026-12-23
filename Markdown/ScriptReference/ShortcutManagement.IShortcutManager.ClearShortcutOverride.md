---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager.ClearShortcutOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager.ClearShortcutOverride.html"
source_sha256: 79a66b3ac743316fe266577a7e400250511ed919723537044e0c9cf41c265cf1
---

# [IShortcutManager](ShortcutManagement.IShortcutManager.md).ClearShortcutOverride

## Declaration

```csharp
public void ClearShortcutOverride(string shortcutId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shortcutId | ID of shortcut to clear override for. |

### Description

Clears the binding for shortcut with given shortcut ID from the active profile.

Throws `ArgumentNullException` if `shortcutId` is `null`. Throws `InvalidOperationException` if the active profile is read-only, i.e. when [IsReadOnlyProfile](ShortcutManagement.IShortcutManager.IsReadOnlyProfile.md) returns `true` for [activeProfileId](ShortcutManagement.IShortcutManager-activeProfileId.md). Throws `InvalidArgumentException` when `shortcutId` is not an available shortcut ID, i.e. when [GetAvailableShortcutIds](ShortcutManagement.IShortcutManager.GetAvailableShortcutIds.md) does not contain `shortcutId`.
