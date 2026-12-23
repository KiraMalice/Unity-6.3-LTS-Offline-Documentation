---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager.IsProfileReadOnly.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager.IsProfileReadOnly.html"
source_sha256: 39a4be527c75d4ac8668acd7820a837cff7276737c7f80a56cd463b6012f404b
---

# [IShortcutManager](ShortcutManagement.IShortcutManager.md).IsProfileReadOnly

## Declaration

```csharp
public bool IsProfileReadOnly(string profileId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| profileId | ID of profile to determine read-only status for. |

### Returns

**bool**
`true` if the profile with ID `profileId` is read-only: otherwise, `false`.

### Description

Is the profile for the given profile ID *read-only*?

Profiles that are read-only cannot be modified, e.g. [RebindShortcut](ShortcutManagement.IShortcutManager.RebindShortcut.md) requires that [activeProfileId](ShortcutManagement.IShortcutManager-activeProfileId.md) does not reference a read-only profile. Use this method to ensure that methods that require the active profile ID to not be read-only won't throw `ArgumentException`.
