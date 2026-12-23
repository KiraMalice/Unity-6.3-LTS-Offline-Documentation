---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Social.CreateAchievement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Social.CreateAchievement.html"
source_sha256: 52f78e80d0197f0e05e08d77bf5ace79b701bf3833942c205f11125203adbf78
---

**Method group is Obsolete**

# [Social](Social.md).CreateAchievement

## Declaration

```csharp
Obsolete 


public static IAchievement CreateAchievement();
```

### Description

Create an IAchievement instance.

```csharp
using UnityEngine;
using UnityEngine.SocialPlatforms;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        IAchievement achievement = Social.CreateAchievement();
        achievement.id = "Achievement01";
        achievement.percentCompleted = 100.0;
        achievement.ReportProgress(result => {
            if (result)
                Debug.Log("Successfully reported progress");
            else
                Debug.Log("Failed to report progress");
        });
    }
}
```
