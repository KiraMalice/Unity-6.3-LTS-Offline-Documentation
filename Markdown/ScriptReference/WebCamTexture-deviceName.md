---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture-deviceName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture-deviceName.html"
source_sha256: 21b2e91ffd037f1a9da01258563a88d941f09f8ef2b13334198afae4fa6424c8
---

# [WebCamTexture](WebCamTexture.md).deviceName

## Declaration

```csharp
public string deviceName;
```

### Description

Set this to specify the name of the device to use.

This only has an effect when set while the camera is not running.  
  
**Note:** If you want to use WebCamTexture to get the camera stream from a device connected through Unity Remote, you must initialize it through the constructor. It's not possible to change the device using [WebCamTexture.deviceName](WebCamTexture-deviceName.md) from regular to remote devices and vice versa.

```csharp
// Sets the device of the WebCamTexture to the first one available and starts playing it
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        WebCamDevice[] devices = WebCamTexture.devices;
        WebCamTexture webcamTexture = new WebCamTexture();

        if (devices.Length > 0)
        {
            webcamTexture.deviceName = devices[0].name;
            webcamTexture.Play();
        }
    }
}
```
