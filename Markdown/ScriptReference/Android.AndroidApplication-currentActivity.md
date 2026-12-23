---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidApplication-currentActivity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidApplication-currentActivity.html"
source_sha256: 357580c425248713e4b8db1f0d15095357fb0def0c21bd4791fee4e4e33fbbd1
---

# [AndroidApplication](Android.AndroidApplication.md).currentActivity

## Declaration

```csharp
public static AndroidJavaObject currentActivity;
```

### Description

Indicates the Java instance of the current activity.

**Notes:**

- This object is managed by Unity runtime, so do not call [AndroidJavaObject.Dispose](AndroidJavaObject.Dispose.md) on it.
- If the application is a service rather than an activity, this property returns null.

Additional resources: [AndroidApplication.currentContext](Android.AndroidApplication-currentContext.md).

```csharp
using UnityEngine;
using UnityEngine.Android;

public class Controller : MonoBehaviour
{
    void Start()
    {
        var isRunningGameActivity = AndroidApplication.currentActivity.Call<string>("getLocalClassName").Equals("com.unity3d.player.UnityPlayerGameActivity");
        var isRunningActivity = AndroidApplication.currentActivity.Call<string>("getLocalClassName").Equals("com.unity3d.player.UnityPlayerActivity");
        Debug.Log($"GameActivity {isRunningGameActivity}");
        Debug.Log($"Activity {isRunningActivity}");
    }
}
```
