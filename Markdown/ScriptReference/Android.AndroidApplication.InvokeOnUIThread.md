---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidApplication.InvokeOnUIThread.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidApplication.InvokeOnUIThread.html"
source_sha256: 6568b9576e0acf8a5e002af7b5764c4a8b02e5c4038f8a180d51928364a017ea
---

# [AndroidApplication](Android.AndroidApplication.md).InvokeOnUIThread

## Declaration

```csharp
public static void InvokeOnUIThread(Unity.Android.Gradle.Manifest.Action action);
```

### Description

Invokes delegate on Android application's UI thread.

**Note:** Certain Android Java functions, such as those related to the user interface can only be called on the UI thread.  
  
Additional resources: [Threads](https://developer.android.com/guide/components/processes-and-threads#Threads)

```csharp
using System;
using UnityEngine;
using UnityEngine.Android;


public class JavaThreads: MonoBehaviour
{
    public void Start()
    {
        AndroidApplication.InvokeOnUIThread(() =>
        {
            // Button can only be added on UI thread
            using var button = new AndroidJavaObject("android.widget.Button", AndroidApplication.currentActivity);
            button.Call("setText", "Hello World");
            using var layoutParams = new AndroidJavaObject("android.widget.LinearLayout$LayoutParams", 500, 100);
            button.Call("setLayoutParams", layoutParams);
            AndroidApplication.unityPlayer
                .Call<AndroidJavaObject>("getFrameLayout")
                .Call("addView", button);
        });
    }
}
```
