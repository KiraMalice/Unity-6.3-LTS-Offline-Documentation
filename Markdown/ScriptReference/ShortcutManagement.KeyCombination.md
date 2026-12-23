---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.KeyCombination.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.KeyCombination.html"
source_sha256: 9c293bf4f5bc5168c7a772bdc1d35982dd552598ad9f85928c689d339bf25ab8
---

# KeyCombination

struct in
UnityEditor.ShortcutManagement

## Declaration

```csharp

```

### Description

Represents a combination of a non-modifier key and zero or more modifier keys.

### Properties

| Property | Description |
| --- | --- |
| [action](ShortcutManagement.KeyCombination-action.md) | Is the action key modifier part of the key combination? The action key represents the Control key on Windows and Linux, and the Command key on macOS. |
| [alt](ShortcutManagement.KeyCombination-alt.md) | Is the Alt key (or Option key on macOS) modifier part of the key combination? |
| [control](ShortcutManagement.KeyCombination-control.md) | Determines if the Control key modifier is part of the key combination. Represents the Control key on Windows, macOS, and Linux. |
| [keyCode](ShortcutManagement.KeyCombination-keyCode.md) | Key code representing non-modifier key of key combination. |
| [modifiers](ShortcutManagement.KeyCombination-modifiers.md) | Modifier keys of key combination. |
| [shift](ShortcutManagement.KeyCombination-shift.md) | Is the Shift key modifier part of key combination? |

### Constructors

| Constructor | Description |
| --- | --- |
| [KeyCombination](ShortcutManagement.KeyCombination-ctor.md) | Creates a new key combination with given key code and shortcut modifiers. |

### Public Methods

| Method | Description |
| --- | --- |
| [ToString](ShortcutManagement.KeyCombination.ToString.md) | Returns string representation of key combination. |
