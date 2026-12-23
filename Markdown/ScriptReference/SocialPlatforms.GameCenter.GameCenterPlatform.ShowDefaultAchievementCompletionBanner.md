---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SocialPlatforms.GameCenter.GameCenterPlatform.ShowDefaultAchievementCompletionBanner.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SocialPlatforms.GameCenter.GameCenterPlatform.ShowDefaultAchievementCompletionBanner.html"
source_sha256: aba7da4b105082db65686b5c3c0121a98205ccf0ec4c9c6d3ef58392d019043c
---

**Method group is Obsolete**

# [GameCenterPlatform](SocialPlatforms.GameCenter.GameCenterPlatform.md).ShowDefaultAchievementCompletionBanner

## Declaration

```csharp
Obsolete 


public static void ShowDefaultAchievementCompletionBanner(bool value);
```

### Description

Show the default iOS banner when achievements are completed.

This only works on iOS 5.0+ and does nothing on older versions.
Code example:

```csharp
using UnityEngine;
using UnityEngine.SocialPlatforms.GameCenter;

public class DoAchievement : MonoBehaviour
{
    void Start()
    {
        GameCenterPlatform.ShowDefaultAchievementCompletionBanner(true);
        Social.localUser.Authenticate(success => {
            if (success)
                ReportAchievement();
            else
                Debug.Log("Failed to authenticate");
        });
    }

    void ReportAchievement()
    {
        Social.ReportProgress("Achievement01", 100, (result) => {
            Debug.Log(result ? "Reported achievement" : "Failed to report achievement");
        });
    }
}
```
