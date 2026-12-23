---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer-allowRoll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer-allowRoll.html"
source_sha256: 29f5b995e1d31750e916be62eac6678df6f9b28e05f623c5120dc0414f02f0eb
---

# [ParticleSystemRenderer](ParticleSystemRenderer.md).allowRoll

## Declaration

```csharp
public bool allowRoll;
```

### Description

Allow billboard particles to roll around their z-axis.

Allows billboards to roll with the Camera. It is often useful to disable this option when using VR, to give particles a more believable grounding in the world.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{

    private ParticleSystemRenderer psr;
    public bool allowRoll = true;

    void Start()
    {
        psr = GetComponent<ParticleSystemRenderer>();
        psr.material = new Material(Shader.Find("Sprites/Default"));
    }

    void Update()
    {
        var psr = GetComponent<ParticleSystemRenderer>();
        psr.allowRoll = allowRoll;

        Camera.main.transform.rotation = Quaternion.Euler(0.0f, 0.0f, Mathf.Sin(Time.time * 0.2f) * 90.0f);
    }

    void OnGUI()
    {
        allowRoll = GUI.Toggle(new Rect(25, 45, 200, 30), allowRoll, "Allow Roll");
    }
}
```
