---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidApplication-unityPlayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidApplication-unityPlayer.html"
source_sha256: a2226c91e7669bb5947c9bf1634fd284b131aa82d367cd32782d848c51e32f29
---

# [AndroidApplication](Android.AndroidApplication.md).unityPlayer

## Declaration

```csharp
public static AndroidJavaObject unityPlayer;
```

### Description

Indicates the Unity bridge Java instance used by an activity or a service.

You can access this property from Unity's main thread which means you can use it in `Start()`, `Awake()`, or in methods with [RuntimeInitializeOnLoadMethodAttribute](RuntimeInitializeOnLoadMethodAttribute.md). However, you cannot access it from constructors or field initializers as these are called on the loader thread.  
  
**Note:** This object is managed by Unity runtime, so do not call [AndroidJavaObject.Dispose](AndroidJavaObject.Dispose.md) on it.

```csharp
using UnityEngine;
using UnityEngine.Android;

public class Controller : MonoBehaviour
{
    void Start()
    {
        var bridgeClass = AndroidApplication.unityPlayer.Call<string>("toString");
        var isActivity = bridgeClass.StartsWith("com.unity3d.player.UnityPlayerForActivityOrService");
        var isGameActivity = bridgeClass.StartsWith("com.unity3d.player.UnityPlayerForGameActivity");
        Debug.Log($"Class for Activity: {isActivity}, Class for GameActivity: {isGameActivity}");
    }
}
```
