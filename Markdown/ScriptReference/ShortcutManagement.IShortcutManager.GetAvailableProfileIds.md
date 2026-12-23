---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager.GetAvailableProfileIds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager.GetAvailableProfileIds.html"
source_sha256: 2d1949ff075a95f5174f194417c69e0174bb48f12544979f368c8301c99c988f
---

# [IShortcutManager](ShortcutManagement.IShortcutManager.md).GetAvailableProfileIds

## Declaration

```csharp
public IEnumerable<string> GetAvailableProfileIds();
```

### Returns

**IEnumerable<string>**
Enumerable of available profile IDs.

### Description

Returns an enumeration of all of avaliable profile IDs.

Profiles loaded from disk or created using [CreateProfile](ShortcutManagement.IShortcutManager.CreateProfile.md) are available unless deleted with [DeleteProfile](ShortcutManagement.IShortcutManager.DeleteProfile.md). Note that the returned enumeration always includes the default profile ID [ShortcutManager.defaultProfileId](ShortcutManagement.ShortcutManager-defaultProfileId.md).
