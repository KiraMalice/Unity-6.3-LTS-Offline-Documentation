---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SplashScreen-isFinished.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SplashScreen-isFinished.html"
source_sha256: 417fd6da24529b93ba005586b4eac34e02aad66612e37193eb2729bef2fd2f99
---

# [SplashScreen](Rendering.SplashScreen.md).isFinished

## Declaration

```csharp
public static bool isFinished;
```

### Description

Returns true once the splash screen has finished. This is once all logos have been shown for their specified duration.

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
