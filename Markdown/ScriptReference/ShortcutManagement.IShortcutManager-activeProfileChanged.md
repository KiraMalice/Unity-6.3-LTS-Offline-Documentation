---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager-activeProfileChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager-activeProfileChanged.html"
source_sha256: 1347ec20173e81f3bb1051004045325ac55c89b77bb4b2f9db3f76ab670efe65
---

# [IShortcutManager](ShortcutManagement.IShortcutManager.md).activeProfileChanged

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Active profile changed event handler. |

### Description

Raised when the ID of the active profile is changed.

This event is raised when the active profile is changed, e.g. when [activeProfileId](ShortcutManagement.IShortcutManager-activeProfileId.md) changes. It is not raised when the shortcut overrides of the active profile are changed, e.g. via [RebindShortcut](ShortcutManagement.IShortcutManager.RebindShortcut.md) or [ClearShortcutOverride](ShortcutManagement.IShortcutManager.ClearShortcutOverride.md).
