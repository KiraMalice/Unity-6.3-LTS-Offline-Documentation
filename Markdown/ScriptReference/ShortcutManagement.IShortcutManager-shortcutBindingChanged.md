---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager-shortcutBindingChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager-shortcutBindingChanged.html"
source_sha256: 89df1ecdd4d77b3a11891a045735804891a58f023a6b60c8771f3074e016cffe
---

# [IShortcutManager](ShortcutManagement.IShortcutManager.md).shortcutBindingChanged

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Shortcut binding changed event handler. |

### Description

Raised when shortcut overrides are changed on the active profile.

This event is raised when the shortcut overrides are changed on the active profile, e.g. via [RebindShortcut](ShortcutManagement.IShortcutManager.RebindShortcut.md) or [ClearShortcutOverrides](ShortcutManagement.IShortcutManager.ClearShortcutOverrides.md). It is not raised when shortcut overrides change in response to changing the active profile changed (use [activeProfileChanged](ShortcutManagement.IShortcutManager-activeProfileChanged.md) instead).
