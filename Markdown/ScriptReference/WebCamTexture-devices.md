---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture-devices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture-devices.html"
source_sha256: ea9d49793d1ec84fe3ed7de4639af6644ef6e950f136198ee94fd1ae33e51866
---

# [WebCamTexture](WebCamTexture.md).devices

## Declaration

```csharp
public static WebCamDevice[] devices;
```

### Description

Return a list of available devices.

This queries the system for the list of devices connected and it can be slow.
You should cache this value by keeping a copy of the result if you want to use it repeatedly.  
  
**Note:** On devices running Android 10 and newer versions, this list includes both [logical and physical](https://developer.android.com/media/camera/camera2/multi-camera#logical) cameras, if the device exposes them. On Android 9, this list includes only logical cameras because requesting characteristics for physical cameras isn't supported.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    // Gets the list of devices and prints them to the console.
    void Start()
    {
        WebCamDevice[] devices = WebCamTexture.devices;
        for (int i = 0; i < devices.Length; i++)
            Debug.Log(devices[i].name);
    }
}
```
