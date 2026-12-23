---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager.RenameProfile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager.RenameProfile.html"
source_sha256: 77bfe979cc7dcfed0bcc691e4d58deb0f913ab6a23d7d6a0e7853c84b8d31b83
---

# [IShortcutManager](ShortcutManagement.IShortcutManager.md).RenameProfile

## Declaration

```csharp
public void RenameProfile(string profileId,
string newProfileId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| profileId | ID of existing profile. |
| newProfileId | New ID for profile. |

### Description

Renames the ID of a profile.

Changes the ID of the  
  
Throws `ArgumentNullException` if `profileId` or `newProfileId` is null. Throws `ArgumentException` if `profileId` is not available. Throws `ArgumentException` if profile is read-only, i.e. [IsProfileReadOnly](ShortcutManagement.IShortcutManager.IsProfileReadOnly.md) returns `true` for `profileId`. Throws `ArgumentException` if `newProfileId` is already available, i.e. when [GetAvailableProfileIds](ShortcutManagement.IShortcutManager.GetAvailableProfileIds.md) contains `newProfileId`. Throws `ArgumentException` if newProfileId is invalid.
