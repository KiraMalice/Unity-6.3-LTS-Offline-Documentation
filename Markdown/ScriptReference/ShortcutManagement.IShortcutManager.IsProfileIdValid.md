---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager.IsProfileIdValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager.IsProfileIdValid.html"
source_sha256: 928170611bbe54e03fb2931c3f7e1abafb7fad27d5fe0a040670571941d4327d
---

# [IShortcutManager](ShortcutManagement.IShortcutManager.md).IsProfileIdValid

## Declaration

```csharp
public bool IsProfileIdValid(string profileId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| profileId | The profile ID to be checked. If a null string is specified, the method throws an ArgumentNullException error. |

### Returns

**bool**
Returns `true` if the profile ID is valid. Returns `false` if the profile ID is empty or equals [ShortcutManager.defaultProfileId](ShortcutManagement.ShortcutManager-defaultProfileId.md).

### Description

Checks that the profile ID is valid.

A Profile ID cannot be empty and it cannot contain invalid characters. Invalid file characters are specific to each file system. Use this method to avoid an `ArgumentException` error from methods that require a valid profile ID.
