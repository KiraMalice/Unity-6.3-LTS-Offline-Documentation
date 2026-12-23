---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager.GetAvailableShortcutIds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager.GetAvailableShortcutIds.html"
source_sha256: 23e003d8c68fd9d3a8fc5dd46180fa7f7e9884b404654e740f3c7ec81c8233a6
---

# [IShortcutManager](ShortcutManagement.IShortcutManager.md).GetAvailableShortcutIds

## Declaration

```csharp
public IEnumerable<string> GetAvailableShortcutIds();
```

### Returns

**IEnumerable<string>**
Enumeration of available shortcut IDs.

### Description

Returns an enumeration of all available shortcut IDs.

The returned enumeration depends on the active profile ([activeProfileId](ShortcutManagement.IShortcutManager-activeProfileId.md)). Throws `ArgumentNullException` if `shortcutId` is `null`. Throws `ArgumentException` if `shortcutId` is not available, i.e. when [GetAvailableShortcutIds](ShortcutManagement.IShortcutManager.GetAvailableShortcutIds.md) does not contain `shortcutId`.
