---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.PIX.BeginGPUCapture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.PIX.BeginGPUCapture.html"
source_sha256: 9855a8da0ce173851a6e0a98d7c3eee39ad2a636b3dfff42249c82da4fdca586
---

# [PIX](Rendering.PIX.md).BeginGPUCapture

## Declaration

```csharp
public static void BeginGPUCapture();
```

### Description

Begins a GPU frame capture in PIX. If not running via PIX, or as a development build, then it has no effect.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class PixControl : MonoBehaviour
{
    public int frameCaptureCount = 1;

    int frameCount = 0;
    bool capturing = false;

    void Awake()
    {
        if (PIX.IsAttached())
        {
            PIX.BeginGPUCapture();
            capturing = true;
        }
    }

    void Update()
    {
        if (frameCount > frameCaptureCount && capturing)
        {
            PIX.EndGPUCapture();
            capturing = false;
        }

        frameCount++;
    }
}
```
