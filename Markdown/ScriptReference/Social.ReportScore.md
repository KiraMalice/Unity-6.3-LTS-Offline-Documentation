---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Social.ReportScore.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Social.ReportScore.html"
source_sha256: 7343fa1ff6dedb63a22747177fd21f5500a811324e80862e7f89c90666ac37c5
---

**Method group is Obsolete**

# [Social](Social.md).ReportScore

## Declaration

```csharp
Obsolete 


public static void ReportScore(long score,
string board,
Action<bool> callback);
```

### Description

Report a score to a specific leaderboard.

```csharp
using UnityEngine;
using UnityEngine.SocialPlatforms;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void ReportScore(long score, string leaderboardID)
    {
        Debug.Log("Reporting score " + score + " on leaderboard " + leaderboardID);
        Social.ReportScore(score, leaderboardID, success => {
            Debug.Log(success ? "Reported score successfully" : "Failed to report score");
        });
    }
}
```
