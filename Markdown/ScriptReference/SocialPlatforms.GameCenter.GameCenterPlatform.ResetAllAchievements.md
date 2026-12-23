---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SocialPlatforms.GameCenter.GameCenterPlatform.ResetAllAchievements.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SocialPlatforms.GameCenter.GameCenterPlatform.ResetAllAchievements.html"
source_sha256: 87369df35134b9814da5e3270c90a056b2ae1bf84d50c9a147a195f1f918a80b
---

**Method group is Obsolete**

# [GameCenterPlatform](SocialPlatforms.GameCenter.GameCenterPlatform.md).ResetAllAchievements

## Declaration

```csharp
Obsolete 


public static void ResetAllAchievements(Action<bool> callback);
```

### Description

Reset all the achievements for the local user.

Only affects the currently running game.
Code example:

```csharp
using UnityEngine;
using UnityEngine.SocialPlatforms.GameCenter;

public class Reset : MonoBehaviour
{
    void Start()
    {
        GameCenterPlatform.ResetAllAchievements((resetResult) => {
            Debug.Log((resetResult) ? "Reset done." : "Reset failed.");
        });
    }
}
```
