---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager.DeleteProfile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager.DeleteProfile.html"
source_sha256: 2d4231051e1c9e03423708660bedd8542ba6e0c83dde94a0eb6c77fd331f73ca
---

# [IShortcutManager](ShortcutManagement.IShortcutManager.md).DeleteProfile

## Declaration

```csharp
public void DeleteProfile(string profileId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| profileId | ID of profile to delete. |

### Description

Deletes profile with the given profile ID.

Throws `ArgumentNullException` if `profileId` is `null`. Throws `ArgumentException` if `profileId` is not avaliable, i.e. when [GetAvailableProfileIds](ShortcutManagement.IShortcutManager.GetAvailableProfileIds.md) does not contain `profileId`. Throws `ArgumentException` if `profileId` is read-only, i.e. when [IsProfileReadOnly](ShortcutManagement.IShortcutManager.IsProfileReadOnly.md) returns `true` for `profileId`.
