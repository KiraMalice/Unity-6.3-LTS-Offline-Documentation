---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.PhotoCapture.SupportedResolutions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.PhotoCapture.SupportedResolutions.html"
source_sha256: 7f3867b56fc582249a22c7bcdb069dd9872b960a306d0e3521fe6ab7f0e07e88
---

# [PhotoCapture](Windows.WebCam.PhotoCapture.md).SupportedResolutions

## Declaration

```csharp
public static IEnumerable<Resolution> SupportedResolutions;
```

### Description

A list of all the supported device resolutions for taking pictures.

```csharp
using UnityEngine;
using System.Collections;
using UnityEngine.Windows.WebCam;

public class PhotoCaptureResolutionExample : MonoBehaviour
{
    // Use this for initialization
    void Start()
    {
        foreach (Resolution resolution in PhotoCapture.SupportedResolutions)
        {
            Debug.Log(resolution);
        }
    }
}
```

Prints out a list of all the supported device resolutions that can be used when taking pictures.
