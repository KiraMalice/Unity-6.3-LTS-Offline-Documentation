---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SplashScreen.Begin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SplashScreen.Begin.html"
source_sha256: 64f70900fc0fb1444594f75538d4ab6be033e90e6420b89d76329cedc6f22e78
---

# [SplashScreen](Rendering.SplashScreen.md).Begin

## Declaration

```csharp
public static void Begin();
```

### Description

Initializes the splash screen so it is ready to begin drawing. Call this before you start calling [SplashScreen.Draw](Rendering.SplashScreen.Draw.md). Internally this function resets the timer and prepares the logos for drawing.

```csharp
using System.Collections;
using UnityEngine;
using UnityEngine.Rendering;

// This example shows how you could draw the splash screen at the start of a Scene. This is a good way to integrate the splash screen with your own or add extras such as Audio.
public class SplashScreenExample : MonoBehaviour
{
    IEnumerator Start()
    {
        Debug.Log("Showing splash screen");
        SplashScreen.Begin();
        while (!SplashScreen.isFinished)
        {
            SplashScreen.Draw();
            yield return null;
        }
        Debug.Log("Finished showing splash screen");
    }
}
```
