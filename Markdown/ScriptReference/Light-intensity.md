---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-intensity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-intensity.html"
source_sha256: 23f14de17156ee9ae615b837d4de3f9bfef2758e514306179b81d3aa834d64e6
---

# [Light](Light.md).intensity

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public float intensity;
```

### Description

The Intensity of a light is multiplied with the Light color.

The value can be between 0 and 8. This allows you to create over bright lights.

```csharp
using UnityEngine;

public class example : MonoBehaviour
{
    Light myLight;

    void Start()
    {
        myLight = GetComponent<Light>();
    }

    void Update()
    {
        myLight.intensity = Mathf.PingPong(Time.time, 8);
    }
}
```
