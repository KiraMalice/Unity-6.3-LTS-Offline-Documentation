---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.PIX.IsAttached.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.PIX.IsAttached.html"
source_sha256: 3a7d552541d923bc1abe489b35be2b91b642c37a8451e4c4eaaa34c27159f2b0
---

# [PIX](Rendering.PIX.md).IsAttached

## Declaration

```csharp
public static bool IsAttached();
```

### Description

Returns true if running via PIX and in a development build.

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
