---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Social.LoadScores.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Social.LoadScores.html"
source_sha256: d4916b85886d2cb9376ebbb2f8524ee5ff537fea10ad6cf86bcfb4410cf86c1a
---

**Method group is Obsolete**

# [Social](Social.md).LoadScores

## Declaration

```csharp
Obsolete 


public static void LoadScores(string leaderboardID,
Action<IScore[]> callback);
```

### Description

Load a default set of scores from the given leaderboard.

This uses default leaderboard parameters.

```csharp
using UnityEngine;
using UnityEngine.SocialPlatforms;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Social.LoadScores("Leaderboard01", scores => {
            if (scores.Length > 0)
            {
                Debug.Log("Got " + scores.Length + " scores");
                string myScores = "Leaderboard:\n";
                foreach (IScore score in scores)
                    myScores += "\t" + score.userID + " " + score.formattedValue + " " + score.date + "\n";
                Debug.Log(myScores);
            }
            else
                Debug.Log("No scores loaded");
        });
    }
}
```
