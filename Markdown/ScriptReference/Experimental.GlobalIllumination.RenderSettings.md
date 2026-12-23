---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GlobalIllumination.RenderSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GlobalIllumination.RenderSettings.html"
source_sha256: 4a56c5a562e14f909a86b6abea1a999a53d4b05e2b1d0fe32f9d49501d5ea2a1
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# RenderSettings

class in
UnityEngine.Experimental.GlobalIllumination

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Render settings related to Global Illumination.

`RenderSettings` classes contain values for visual elements in your scene.  
  
Adjust the properties of a `RenderSettings` class to change how a scene looks at runtime.  
  
To change other render settings, use the UnityEngine.RenderSettings class.

```csharp
using UnityEngine;
using static UnityEngine.Experimental.GlobalIllumination.RenderSettings;

public class MonoBehaviourScript : MonoBehaviour
{
    [SerializeField]
    private bool enableRadianceAmbientProbe = true;

    void Start()
    {
        useRadianceAmbientProbe = enableRadianceAmbientProbe; // Simply set true/false as needed

        Debug.Log("Radiance Ambient Probe Enabled: " + useRadianceAmbientProbe);
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [useRadianceAmbientProbe](Experimental.GlobalIllumination.RenderSettings-useRadianceAmbientProbe.md) | If enabled, ambient trilight will be sampled using the old radiance sampling method. |
