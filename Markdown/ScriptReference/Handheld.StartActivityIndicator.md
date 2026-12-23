---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handheld.StartActivityIndicator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handheld.StartActivityIndicator.html"
source_sha256: f484f2c61337fd142b283a4679ac1618fcdbccb82b2e3b3a5ef17d22a2f5f38a
---

# [Handheld](Handheld.md).StartActivityIndicator

## Declaration

```csharp
public static void StartActivityIndicator();
```

### Description

Starts os activity indicator.

Please be warned that this informs os ui system to start.
For actual animation to take effect you usually need to wait till the end of this frame.
So if you want activity indicator to be animated during synced operation, please use coroutines.
Note: You can't move the activity indicator invoked by this method.

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.SceneManagement;

public class Example2 : MonoBehaviour
{
    IEnumerator Load()
    {
        #if UNITY_IPHONE
        Handheld.SetActivityIndicatorStyle(iOS.ActivityIndicatorStyle.Gray);
        #elif UNITY_ANDROID
        Handheld.SetActivityIndicatorStyle(AndroidActivityIndicatorStyle.Small);
        #endif

        Handheld.StartActivityIndicator();
        yield return new WaitForSeconds(0);
        SceneManager.LoadScene("My Next Scene");
    }

    void OnGUI()
    {
        if (GUI.Button(new Rect(10, 10, 200, 200), "Load!"))
            StartCoroutine(Load());
    }
}
```
