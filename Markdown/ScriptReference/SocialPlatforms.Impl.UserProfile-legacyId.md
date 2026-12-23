---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SocialPlatforms.Impl.UserProfile-legacyId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SocialPlatforms.Impl.UserProfile-legacyId.html"
source_sha256: 4a290ccd3329f07a69601a5eceb44c1749ab5a434783c03b4bed4e144ec0d8a5
---

**Removed**

# [UserProfile](SocialPlatforms.Impl.UserProfile.md).legacyId

## Declaration

```csharp
Obsolete 

public string legacyId;
```

### Description

Returns the ID provided in the Apple GameKit by GKPlayer.playerID (deprecated and marked obsolete in iOS 12.4).

For devices running iOS version 12.4 and later, IUserProfile.id returns [GKPlayer.teamPlayerID](https://developer.apple.com/documentation/gamekit/gkplayer/3174857-teamplayerid?language=objc).  
  
For devices running iOS version 12.3 and earlier, IUserProfile.id returns [GKPlayer.playerID](https://developer.apple.com/documentation/gamekit/gkplayer/1521127-playerid?language=objc).  
  
Use IUserProfile.id instead of UserProfile.legacyId. Only use UserProfile.legacyId if you need to access [GKPlayer.playerID](https://developer.apple.com/documentation/gamekit/gkplayer/1521127-playerid?language=objc) to migrate player data in your existing project.
