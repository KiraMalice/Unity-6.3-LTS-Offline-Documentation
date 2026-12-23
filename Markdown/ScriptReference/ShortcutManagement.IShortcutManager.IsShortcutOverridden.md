---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager.IsShortcutOverridden.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager.IsShortcutOverridden.html"
source_sha256: 68befc04a643c08cafe703393901d4b84858e0a9da0e093064229d1e50531ba7
---

# [IShortcutManager](ShortcutManagement.IShortcutManager.md).IsShortcutOverridden

## Declaration

```csharp
public bool IsShortcutOverridden(string shortcutId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shortcutId | ID of shortcut to determine overridden status for. |

### Returns

**bool**
`true` if the shortcut with ID `shortcutId` is overridden in the active profile; otherwise, `false`.

### Description

Does the active profile override the binding for the given shortcut ID?

Returns `true` if the profile referenced by [activeProfileId](ShortcutManagement.IShortcutManager-activeProfileId.md) overrides the binding for the given shortcut ID. This includes the cases where the binding is overridden to the same as the default or to the empty binding. It returns false if the active profile does not specify a binding for the given shortcut ID.  
  
Throws `ArgumentNullException` if `shortcutId` is `null`. Throws `ArgumentException` if `shortcutId` is not available, i.e. when [GetAvailableShortcutIds](ShortcutManagement.IShortcutManager.GetAvailableShortcutIds.md) does not contain `shortcutId`.
