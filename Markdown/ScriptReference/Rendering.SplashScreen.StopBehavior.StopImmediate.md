---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SplashScreen.StopBehavior.StopImmediate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SplashScreen.StopBehavior.StopImmediate.html"
source_sha256: 1ca57ba74cde2306ed74fc1c7bea7debf10536fdebf5b555efa9bfa38d426788
---

# [SplashScreen.StopBehavior](Rendering.SplashScreen.StopBehavior.md).StopImmediate

## Declaration

```csharp

```

### Description

Immediately stop rendering the SplashScreen.

```csharp
using System.Collections;
using UnityEngine;
using UnityEngine.Rendering;

// This example shows how the Splash Screen can be canceled early via the user pressing any key.
public class Example : MonoBehaviour
{
    public SplashScreen.StopBehavior stopBehavior;

    void Start()
    {
        StartCoroutine(SplashScreenController());
    }

    IEnumerator SplashScreenController()
    {
        SplashScreen.Begin();
        while (!SplashScreen.isFinished)
        {
            // Fade to the background if the user presses any key during the Splash Screen rendering.
            if (Input.anyKeyDown)
            {
                SplashScreen.Stop(stopBehavior);
                break;
            }
            yield return null;
        }
    }
}
```
