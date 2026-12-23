---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.Permission.HasUserAuthorizedPermission.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.Permission.HasUserAuthorizedPermission.html"
source_sha256: d1fe75d0f10b3486884feffdecd22e1dee5882f21666056f22fdde04163909a8
---

# [Permission](Android.Permission.md).HasUserAuthorizedPermission

## Declaration

```csharp
public static bool HasUserAuthorizedPermission(string permission);
```

### Parameters

| Parameter | Description |
| --- | --- |
| permission | A string representing the permission to request. For permissions which Unity has not predefined, you can provide Android's in-built permission strings such as "android.permission.READ\_CONTACTS". For a list of permission strings, refer to Android's documentation on  [Manifest.permission](https://developer.android.com/reference/android/Manifest.permission). |

### Returns

**bool**
Whether the requested permission has been granted.

### Description

Check if the user has granted access to a device resource or information that requires authorization.

```csharp
using UnityEngine;
using UnityEngine.Android;

public class CheckPermissionScript : MonoBehaviour
{
    void Start()
    {
        if (Permission.HasUserAuthorizedPermission(Permission.Microphone))
            Debug.Log("Microphone permission has been granted.");
    }
}
```
