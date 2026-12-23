---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Social.CreateLeaderboard.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Social.CreateLeaderboard.html"
source_sha256: 06301ba15a86e764b0a60c05209ee6fa965779899a0f90a919f38dea2f7aab33
---

**Method group is Obsolete**

# [Social](Social.md).CreateLeaderboard

## Declaration

```csharp
Obsolete 


public static ILeaderboard CreateLeaderboard();
```

### Description

Create an ILeaderboard instance.

```csharp
using UnityEngine;
using UnityEngine.SocialPlatforms;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    // Use this for initialization
    void Start()
    {
        ILeaderboard leaderboard = Social.CreateLeaderboard();
        leaderboard.id = "Leaderboard012";
        leaderboard.LoadScores(result =>
        {
            Debug.Log("Received " + leaderboard.scores.Length + " scores");
            foreach (IScore score in leaderboard.scores)
                Debug.Log(score);
        });
    }

    // Update is called once per frame
    void Update()
    {
    }
}
```

```csharp
using UnityEngine;
using UnityEngine.SocialPlatforms;
using System.Collections;

public class Example : MonoBehaviour
{
    ILeaderboard m_Leaderboard;

    void DoLeaderboard()
    {
        m_Leaderboard = Social.CreateLeaderboard();
        m_Leaderboard.id = "Leaderboard01";
        m_Leaderboard.LoadScores(result => DidLoadLeaderboard(result));
    }

    void DidLoadLeaderboard(bool result)
    {
        Debug.Log("Received " + m_Leaderboard.scores.Length + " scores");
        foreach (IScore score in m_Leaderboard.scores)
            Debug.Log(score);
    }
}
```
