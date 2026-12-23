---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WaitForSecondsRealtime-waitTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WaitForSecondsRealtime-waitTime.html"
source_sha256: e96102354b727c3522d122c8d9fb085080aa71dcf31021ee8ad118e87d49f865
---

# [WaitForSecondsRealtime](WaitForSecondsRealtime.md).waitTime

## Declaration

```csharp
public float waitTime;
```

### Description

The given amount of seconds that the yield instruction will wait for.

```csharp
using System.Collections;
using UnityEngine;

public class WaitForSecondsRealtimeExample : MonoBehaviour
{
    public float waitTime = 3;

    WaitForSecondsRealtime waitForSecondsRealtime;

    IEnumerator DoWaitTest()
    {
        Debug.Log("Start waiting: " + Time.realtimeSinceStartup);

        if (waitForSecondsRealtime == null)
            waitForSecondsRealtime = new WaitForSecondsRealtime(waitTime);
        else
            waitForSecondsRealtime.waitTime = waitTime;
        yield return waitForSecondsRealtime;

        Debug.Log("End waiting: " + Time.realtimeSinceStartup);
    }

    void OnGUI()
    {
        if (GUILayout.Button("Start Waiting"))
        {
            StartCoroutine(DoWaitTest());
        }
    }
}
```
