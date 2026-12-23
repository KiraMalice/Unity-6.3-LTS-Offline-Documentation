---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-deviceOrientation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-deviceOrientation.html"
source_sha256: 72ae89d2678223eda81d419464af1b1f65c01029158d6252946efe629769b154
---

# [Input](Input.md).deviceOrientation

## Declaration

```csharp
public static DeviceOrientation deviceOrientation;
```

### Description

Device physical orientation as reported by OS. (Read Only)

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    AudioSource audioSource;

    void Start()
    {
        audioSource = GetComponent<AudioSource>();
    }

    void Update()
    {
        if (Input.deviceOrientation == DeviceOrientation.FaceDown)
            audioSource.Play();
    }
}
```
