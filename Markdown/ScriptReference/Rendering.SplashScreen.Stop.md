---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SplashScreen.Stop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SplashScreen.Stop.html"
source_sha256: a82560dc553dc6ced1e10078939d5833aa104053135c48cea26a1c998642a057
---

# [SplashScreen](Rendering.SplashScreen.md).Stop

## Declaration

```csharp
public static void Stop(Rendering.SplashScreen.StopBehavior stopBehavior);
```

### Description

Stop the SplashScreen rendering.

```csharp
using System.Collections;
using UnityEngine;
using UnityEngine.Rendering;

// This example shows how the SplashScreen can be canceled early via the user pressing any key.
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
            // Fade to the background if the user presses any key during the splash screen rendering.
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
