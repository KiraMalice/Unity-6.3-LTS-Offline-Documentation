---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.Permission.ShouldShowRequestPermissionRationale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.Permission.ShouldShowRequestPermissionRationale.html"
source_sha256: afc4003e3afc51027f0b8cbdb2ef6c67d7d8638c5ea96fbca0959ee2505bbd13
---

# [Permission](Android.Permission.md).ShouldShowRequestPermissionRationale

## Declaration

```csharp
public static bool ShouldShowRequestPermissionRationale(string permission);
```

### Parameters

| Parameter | Description |
| --- | --- |
| permission | A string identifier for permission. This is the value of Android constant. |

### Returns

**bool**
The value returned by equivalent Android method.

### Description

Check whether to display the UI explaining the reason for permission before requesting it.

For more information on this method, refer to [Android developer documentation](https://developer.android.com/reference/android/app/Activity#shouldShowRequestPermissionRationale(java.lang.String)).

```csharp
using UnityEngine;
using UnityEngine.Android;

public class RequestPermissionScript : MonoBehaviour
{
    internal void PermissionCallbacks_PermissionDeniedAndDontAskAgain(string permissionName)
    {
        Debug.Log($"{permissionName} PermissionDeniedAndDontAskAgain");
    }

    internal void PermissionCallbacks_PermissionGranted(string permissionName)
    {
        Debug.Log($"{permissionName} PermissionCallbacks_PermissionGranted");
    }

    internal void PermissionCallbacks_PermissionDenied(string permissionName)
    {
        Debug.Log($"{permissionName} PermissionCallbacks_PermissionDenied");
    }

    void Start()
    {
        if (Permission.HasUserAuthorizedPermission(Permission.Microphone))
        {
            // The user authorized use of the microphone.
        }
        else
        {
            // The user has not authorized microphone usage.
            // Check whether you need to display the rationale for requesting permission
            bool useCallbacks = false;
            if (!useCallbacks)
            {
                if (Permission.ShouldShowRequestPermissionRationale(Permission.Microphone))
                    {
                    // Show a message or inform the user in other ways why your application needs the microphone permission.
                    }
                // Ask for permission or proceed without the functionality enabled.
                Permission.RequestUserPermission(Permission.Microphone);
            }
            else
            {
                var callbacks = new PermissionCallbacks();
                callbacks.PermissionDenied += PermissionCallbacks_PermissionDenied;
                callbacks.PermissionGranted += PermissionCallbacks_PermissionGranted;
                callbacks.PermissionDeniedAndDontAskAgain += PermissionCallbacks_PermissionDeniedAndDontAskAgain;
                Permission.RequestUserPermission(Permission.Microphone, callbacks);
            }
        }
    }
}
```
