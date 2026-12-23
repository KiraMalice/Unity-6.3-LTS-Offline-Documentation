---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SocialPlatforms.IUserProfile-id.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SocialPlatforms.IUserProfile-id.html"
source_sha256: 1e3f68cd17e64123612d0302a4914e5af67379e846d5df892d32b5167bafb1cb
---

**Method group is Obsolete**

# [IUserProfile](SocialPlatforms.IUserProfile.md).id

## Declaration

```csharp
Obsolete 

public string id;
```

### Description

This user's global unique identifier.

For devices running iOS version 12.4 and later, IUserProfile.id returns [GKPlayer.teamPlayerID](https://developer.apple.com/documentation/gamekit/gkplayer/3174857-teamplayerid?language=objc).  
  
For devices running iOS version 12.3 and earlier, IUserProfile.id returns [GKPlayer.playerID](https://developer.apple.com/documentation/gamekit/gkplayer/1521127-playerid?language=objc).  
  
Use IUserProfile.id instead of UserProfile.legacyId. Only use UserProfile.legacyId if you need to access [GKPlayer.playerID](https://developer.apple.com/documentation/gamekit/gkplayer/1521127-playerid?language=objc) to migrate player data in your existing project.
