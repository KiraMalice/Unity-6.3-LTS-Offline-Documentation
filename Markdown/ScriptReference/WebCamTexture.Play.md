---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture.Play.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture.Play.html"
source_sha256: a9375ac9b8b2e172426e82fc6c342fb8a6bef18b9153fa1fd08e86ca615ea68b
---

# [WebCamTexture](WebCamTexture.md).Play

## Declaration

```csharp
public void Play();
```

### Description

Starts the camera.

Call [Application.RequestUserAuthorization](Application.RequestUserAuthorization.md) before creating a
WebCamTexture.

```csharp
// Starts the default camera and assigns the texture to the current renderer
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        WebCamTexture webcamTexture = new WebCamTexture();
        Renderer renderer = GetComponent<Renderer>();
        renderer.material.mainTexture = webcamTexture;
        webcamTexture.Play();
    }
}
```
