---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.RequestUserAuthorization.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.RequestUserAuthorization.html"
source_sha256: e9959428c0fbc86c26dfd204fcd63232c1f6755398ee775d2a1da8c77c3b2a1c
---

# [Application](Application.md).RequestUserAuthorization

## Declaration

```csharp
public static AsyncOperation RequestUserAuthorization(UserAuthorization mode);
```

### Description

Request authorization to use the webcam or microphone on iOS, and the webcam only on WebGL.

`Application.RequestUserAuthorization` is called to request permission for microphone and camera. The application shows a dialog box to the user and waits for the operation to complete before being able to use these features.  
  
**Note:** Use [Application.HasUserAuthorization](Application.HasUserAuthorization.md) to query the result of the operation.

```csharp
using UnityEngine;
using UnityEngine.iOS;
using System.Collections;

// Show WebCams and Microphones on an iPhone/iPad.
// Make sure NSCameraUsageDescription and NSMicrophoneUsageDescription
// are in the Info.plist.

public class ExampleClass : MonoBehaviour
{
    IEnumerator Start()
    {
        FindWebCams();

        yield return Application.RequestUserAuthorization(UserAuthorization.WebCam);
        if (Application.HasUserAuthorization(UserAuthorization.WebCam))
        {
            Debug.Log("webcam found");
        }
        else
        {
            Debug.Log("webcam not found");
        }

        FindMicrophones();

        yield return Application.RequestUserAuthorization(UserAuthorization.Microphone);
        if (Application.HasUserAuthorization(UserAuthorization.Microphone))
        {
            Debug.Log("Microphone found");
        }
        else
        {
            Debug.Log("Microphone not found");
        }
    }

    void FindWebCams()
    {
        foreach (var device in WebCamTexture.devices)
        {
            Debug.Log("Name: " + device.name);
        }
    }

    void FindMicrophones()
    {
        foreach (var device in Microphone.devices)
        {
            Debug.Log("Name: " + device);
        }
    }
}
```
