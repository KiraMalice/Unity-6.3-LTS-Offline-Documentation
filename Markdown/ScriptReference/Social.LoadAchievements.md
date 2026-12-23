---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Social.LoadAchievements.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Social.LoadAchievements.html"
source_sha256: 4a5de82b111aa8f2bbfb3482056d564683c659ac22ee2e64f5e9a340c4de7bad
---

**Method group is Obsolete**

# [Social](Social.md).LoadAchievements

## Declaration

```csharp
Obsolete 


public static void LoadAchievements(Action<IAchievement[]> callback);
```

### Description

Load the achievements the logged in user has already achieved or reported progress on.

```csharp
using UnityEngine;
using UnityEngine.SocialPlatforms;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Social.LoadAchievements(achievements => {
            if (achievements.Length > 0)
            {
                Debug.Log("Got " + achievements.Length + " achievement instances");
                string myAchievements = "My achievements:\n";
                foreach (IAchievement achievement in achievements)
                {
                    myAchievements += "\t" +
                        achievement.id + " " +
                        achievement.percentCompleted + " " +
                        achievement.completed + " " +
                        achievement.lastReportedDate + "\n";
                }
                Debug.Log(myAchievements);
            }
            else
                Debug.Log("No achievements returned");
        });
    }
}
```
