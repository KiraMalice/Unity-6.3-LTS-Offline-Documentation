---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager.CreateProfile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager.CreateProfile.html"
source_sha256: 3480e6099d7a0bef5e92e53ea0dbb6eb96df5efcf2ade06cd9fa8f87bb903a6b
---

# [IShortcutManager](ShortcutManagement.IShortcutManager.md).CreateProfile

## Declaration

```csharp
public void CreateProfile(string profileId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| profileId | ID of created profile. |

### Description

Creates a new profile with the given profile ID.

Throws `ArgumentNullException` if `profileId` is `null`. Throws `ArgumentException` if `profileId` is invalid. Throws `ArgumentException` if `profileId` is not unique, i.e. when [GetAvailableProfileIds](ShortcutManagement.IShortcutManager.GetAvailableProfileIds.md) contains `profileId`.
