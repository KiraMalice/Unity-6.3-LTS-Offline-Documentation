---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SocialPlatforms.ILeaderboard.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SocialPlatforms.ILeaderboard.html"
source_sha256: a7be201cd208fcc5821d110c6acb9188afe3b9f1490977734fbc56f1ee0a393c
---

**Method group is Obsolete**

# ILeaderboard

interface in
UnityEngine.SocialPlatforms

## Declaration

```csharp
Obsolete
```

### Description

The leaderboard contains the scores of all players for a particular game.

Each game can have multiple leaderboards with different scores. A leaderboard object can be customized to perform a particular query. The leaderboard ID defines which leaderboard is being queried and there are filters to narrow down the results,  [UserScope](ILeaderboard.userScope.md),  [TimeScope](ILeaderboard.timeScope.md),  [Range](ILeaderboard.range.md) and [SetUserFilter](ILeaderboard.SetUserFilter.md).
Use Social.CreateLeaderboard to create an instance of this object.
