---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SplashScreen.StopBehavior.FadeOut.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SplashScreen.StopBehavior.FadeOut.html"
source_sha256: 4241e720b3ceef532103ea5e6d3105efe1867ceac0747d141f9e29673bc5d554
---

# [SplashScreen.StopBehavior](Rendering.SplashScreen.StopBehavior.md).FadeOut

## Declaration

```csharp

```

### Description

Jumps to the final stage of the Splash Screen and performs a fade from the background to the game.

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
