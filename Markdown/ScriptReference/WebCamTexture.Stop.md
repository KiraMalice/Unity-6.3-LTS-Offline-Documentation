---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture.Stop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture.Stop.html"
source_sha256: df71e53d3afa6569f702845d63c71d2f4dd7b3bf0963040fddfe905875553b5b
---

# [WebCamTexture](WebCamTexture.md).Stop

## Declaration

```csharp
public void Stop();
```

### Description

Stops the camera.

Call [Application.RequestUserAuthorization](Application.RequestUserAuthorization.md) before creating a
WebCamTexture.

```csharp
// Starts a camera and assigns the texture to the current renderer.
// Stops the camera when the "Stop" button is clicked and released.
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public WebCamTexture webcamTexture;

    void Start()
    {
        webcamTexture = new WebCamTexture();
        webcamTexture.Play();

        Renderer renderer = GetComponent<Renderer>();

        if (webcamTexture.isPlaying)
            renderer.material.mainTexture = webcamTexture;
    }

    void OnGUI()
    {
        if (webcamTexture.isPlaying)
            if (GUILayout.Button("Stop"))
                webcamTexture.Stop();
    }
}
```
