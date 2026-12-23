---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.Quit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.Quit.html"
source_sha256: d8f3ac90d0428380ced29f3807730723fb10a73eb40ca8cc10ae548d521f7744
---

# [Application](Application.md).Quit

## Declaration

```csharp
public static void Quit();
```

### Parameters

| Parameter | Description |
| --- | --- |
| exitCode | An optional exit code to return when the player application terminates on Windows, Mac and Linux. Defaults to 0. |

### Description

Quits the player application.

Shut down the running application. The Application.Quit call is ignored in the Editor.  
  
If you want to use `Application.Quit` when running Unity inside another application, refer to [Unity as a Library](../Manual/UnityasaLibrary.md) documentation.  
  
On the Web platform, `Application.Quit` stops the Web Player but doesn't affect the web page front end. For ways to implement `Application.Quit` and manage resource cleanup, refer to examples in the [web templates](../Manual/webgl-templates.md).  
  
Android and iOS platforms have their own dedicated interfaces to hide and close applications, which might be the preferred way to close applications for some users. Therefore, it's not recommended to create your own way of shutting down with `Application.Quit` to prevent inconsistent user experience between your application and these platform interfaces. If you must programmatically quit an Android application, you can instead move the application to the background via [Activity.moveTaskToBack](https://developer.android.com/reference/android/app/Activity#moveTaskToBack(boolean)). For more information, refer to [Quit a Unity Android application](../Manual/android-quit.md).  
  
For iOS platform, in most cases the termination of application should be left at the user's discretion. Calling `Application.Quit` method in iOS Player might appear to the user that the application has crashed. For more information, refer to [Apple Technical Page qa1561](https://developer.apple.com/library/archive/qa/qa1561/_index.html).

```csharp
using UnityEngine;
using System.Collections;

// Quits the player when the user hits escape

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        if (Input.GetKey("escape"))
        {
            Application.Quit();
        }
    }
}
```
