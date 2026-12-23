---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidApplication.InvokeOnUnityMainThread.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidApplication.InvokeOnUnityMainThread.html"
source_sha256: c55dd42bdc9ee34926fa06665b168d58e45311406191fc45e2b088c2fd9d671b
---

# [AndroidApplication](Android.AndroidApplication.md).InvokeOnUnityMainThread

## Declaration

```csharp
public static void InvokeOnUnityMainThread(Unity.Android.Gradle.Manifest.Action action);
```

### Description

Invokes delegate on Android application's main thread.

This is useful if you receive a Java callback on the UI thread, but want to process result on Unity's main thread.  
  
This method blocks the calling thread until the Unity main thread finishes running the delegate. It has no effect in the Editor.  
  
Additional resources: [Threads](https://developer.android.com/guide/components/processes-and-threads#Threads)

```csharp
using System.Threading;
using UnityEngine;
using UnityEngine.Android;

public class JavaThreads : MonoBehaviour
{
    public class MyButtonListener : AndroidJavaProxy
    {
        public MyButtonListener()
            : base("android.view.View$OnClickListener")
        {
        }

        public void onClick(AndroidJavaObject view)
        {
            Debug.Log($"onClick called on UI thread ${Thread.CurrentThread.ManagedThreadId}");

            AndroidApplication.InvokeOnUnityMainThread(() =>
            {
                Debug.Log($"Delegating to main thread ${Thread.CurrentThread.ManagedThreadId}");
            });

            view.Dispose();
        }
    }
    public void Start()
    {
        AndroidApplication.InvokeOnUIThread(() =>
        {
            // Button can only be added on UI thread
            using var button = new AndroidJavaObject("android.widget.Button", AndroidApplication.currentActivity);
            button.Call("setText", "Hello World");
            using var layoutParams = new AndroidJavaObject("android.widget.LinearLayout$LayoutParams", 500, 100);
            button.Call("setLayoutParams", layoutParams);
            button.Call("setOnClickListener", new MyButtonListener());

            AndroidApplication.unityPlayer
                .Call<AndroidJavaObject>("getFrameLayout")
                .Call("addView", button);
        });
    }
}
```
