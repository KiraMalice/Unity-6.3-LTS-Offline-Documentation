---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidApplication-currentContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidApplication-currentContext.html"
source_sha256: faaba6aa828707220d200395f1fda229d061f38429a80876def24f582688aaaf
---

# [AndroidApplication](Android.AndroidApplication.md).currentContext

## Declaration

```csharp
public static AndroidJavaObject currentContext;
```

### Description

Indicates the Java instance of the current context.

For more information, refer to the Android developer documentation on [Context](https://developer.android.com/reference/android/content/Context).  
  
**Note:** This object is managed by Unity runtime, so do not call [AndroidJavaObject.Dispose](AndroidJavaObject.Dispose.md) on it.

```csharp
using UnityEngine;
using UnityEngine.Android;

public class Controller : MonoBehaviour
{
    void Start()
    {
        var isRunningGameActivity = AndroidApplication.currentContext.Call<string>("getLocalClassName").Equals("com.unity3d.player.UnityPlayerGameActivity");
        var isRunningActivity = AndroidApplication.currentContext.Call<string>("getLocalClassName").Equals("com.unity3d.player.UnityPlayerActivity");
        Debug.Log($"GameActivity {isRunningGameActivity}");
        Debug.Log($"Activity {isRunningActivity}");
    }
}
```
