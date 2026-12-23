---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager-activeProfileId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager-activeProfileId.html"
source_sha256: 4928508d1a012e1a9cf2debc13beefcaecec1282f8bfc005b62a8bbd8c032f04
---

# [IShortcutManager](ShortcutManagement.IShortcutManager.md).activeProfileId

## Declaration

```csharp
public string activeProfileId;
```

### Description

Gets or sets the ID of the currently active profile.

When active profile is changed all shortcut bindings are updated to reflect the overrides of active profile and its ancestors profiles. If the active profile is set to a profile ID of [ShortcutManager.defaultProfileId](ShortcutManagement.ShortcutManager-defaultProfileId.md) then all shortcut bindings will return to their default bindings. Setter throws `ArgumentNullException` if the value is `null`. Setter throws `ArgumentException` if the given profile ID is not available.
