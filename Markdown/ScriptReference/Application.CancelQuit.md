---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.CancelQuit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.CancelQuit.html"
source_sha256: 70dfa9edfb8e16fa7acb4a4575fbf178e756f58a8d2b0cce485cdb9abfa601e3
---

**Method group is Obsolete**

# [Application](Application.md).CancelQuit

## Declaration

```csharp
Obsolete 


public static void CancelQuit();
```

### Description

Cancels quitting the application. This is used for showing a splash screen at the end of a game.

This function only works in the Player.  
  
**Note:** [CancelQuit](Application.CancelQuit.md) is deprecated. Use [Application.wantsToQuit](Application-wantsToQuit.md) instead.  
  
**Note:** This function has no effect on iPhone. Application cannot prevent termination under iPhone OS.

```csharp
using UnityEngine;
using System.Collections;

public class Example : MonoBehaviour
{
    // Delays quitting for 2 seconds and
    // loads the finalsplash level during that time.

    float showSplashTimeout = 2.0f;
    bool  allowQuitting = false;

    void Awake()
    {
        // This game object needs to survive multiple levels
        Application.DontDestroyOnLoad(this.gameObject);
    }

    void OnApplicationQuit()
    {
        // If we haven't already load up the final splash screen level
        if (Application.loadedLevelName.ToLower() != "finalsplash")
        {
            StartCoroutine("DelayedQuit");
        }

        // Don't allow the user to exit until we got permission in
        if (!allowQuitting)
        {
            Application.CancelQuit();
        }
    }

    IEnumerator DelayedQuit()
    {
        Application.LoadLevel("finalsplash");

        // Wait for showSplashTimeout
        yield return new WaitForSeconds(showSplashTimeout);

        // then quit for real
        allowQuitting = true;
        Application.Quit();
    }
}
```
