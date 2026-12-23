---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.InvokeAttached.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.InvokeAttached.html"
source_sha256: 81e8f11aa79df47470f20cce824848a32caaf3100d6c7da85132d1c10a3ef3e9
---

# [AndroidJNI](AndroidJNI.md).InvokeAttached

## Declaration

```csharp
public static void InvokeAttached(Unity.Android.Gradle.Manifest.Action action);
```

### Description

Calls [AndroidJNI.AttachCurrentThread](AndroidJNI.AttachCurrentThread.md) (if necessary) before invoking a delegate, and then calls [AndroidJNI.DetachCurrentThread](AndroidJNI.DetachCurrentThread.md).

**Note:** Use this method to invoke Java methods on threads other than the main thread.

```csharp
using System;
using UnityEngine;
using UnityEngine.Android;

public class JavaThreads : MonoBehaviour
{
    public void Start()
    {
        var t = new System.Threading.Thread(() =>
        {
            AndroidJNI.InvokeAttached(() => Debug.Log(AndroidApplication.currentActivity.Call<string>("getLocalClassName")));
        });
        t.Start();
    }
}
```
