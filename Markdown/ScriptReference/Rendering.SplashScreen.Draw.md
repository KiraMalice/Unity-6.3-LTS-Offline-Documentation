---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SplashScreen.Draw.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SplashScreen.Draw.html"
source_sha256: f63fac362c64948a55baf4e16f80e9fd042730a1c7c8af5454acb2fc321b5ee9
---

# [SplashScreen](Rendering.SplashScreen.md).Draw

## Declaration

```csharp
public static void Draw();
```

### Description

Immediately draws the splash screen. Ensure you have called [SplashScreen.Begin](Rendering.SplashScreen.Begin.md) before you start calling this.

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
