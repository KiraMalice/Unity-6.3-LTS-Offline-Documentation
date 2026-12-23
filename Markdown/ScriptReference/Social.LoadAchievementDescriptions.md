---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Social.LoadAchievementDescriptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Social.LoadAchievementDescriptions.html"
source_sha256: 3cad58db361cda28e56dfa70be8e048d8d20224dd77548ef17b4becabec53fb2
---

**Method group is Obsolete**

# [Social](Social.md).LoadAchievementDescriptions

## Declaration

```csharp
Obsolete 


public static void LoadAchievementDescriptions(Action<IAchievementDescription[]> callback);
```

### Description

Loads the achievement descriptions associated with this application.

This is usually set up outside Unity on some external service provided by the implementation provider. For example, when using GameCenter you need to set up the achievements using iTunes Connect.

```csharp
using UnityEngine;
using UnityEngine.SocialPlatforms;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Social.LoadAchievementDescriptions(descriptions => {
            if (descriptions.Length > 0)
            {
                Debug.Log("Got " + descriptions.Length + " achievement descriptions");
                string achievementDescriptions = "Achievement Descriptions:\n";
                foreach (IAchievementDescription ad in descriptions)
                {
                    achievementDescriptions += "\t" +
                        ad.id + " " +
                        ad.title + " " +
                        ad.unachievedDescription + "\n";
                }
                Debug.Log(achievementDescriptions);
            }
            else
                Debug.Log("Failed to load achievement descriptions");
        });
    }
}
```
