---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerPrefs.Save.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerPrefs.Save.html"
source_sha256: 446613b97e719f6855ccd80b38fb721536d579ef05c20c2f1115194ce3e8c9b8
---

# [PlayerPrefs](PlayerPrefs.md).Save

## Declaration

```csharp
public static void Save();
```

### Description

Saves all modified preferences.

Unity saves preferences automatically during OnApplicationQuit(). On the Universal Windows Platform, Unity writes preferences during application suspend.
For information on the storage location, see [PlayerPrefs](PlayerPrefs.md).  
  
**Note**: Since writing the PlayerPrefs can cause hiccups, it is recommended to not call this function during gameplay.
