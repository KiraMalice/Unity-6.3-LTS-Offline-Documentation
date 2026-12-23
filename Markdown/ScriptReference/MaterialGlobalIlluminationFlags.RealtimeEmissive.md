---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialGlobalIlluminationFlags.RealtimeEmissive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialGlobalIlluminationFlags.RealtimeEmissive.html"
source_sha256: 3228777b986a3ae8acc95fb8ce8c631fb3bccae02293034e05ea55f1927edbaa
---

# [MaterialGlobalIlluminationFlags](MaterialGlobalIlluminationFlags.md).RealtimeEmissive

## Declaration

```csharp

```

### Description

The emissive lighting will affect Enlighten Realtime Global Illumination. It emits lighting into real-time lightmaps and real-time Light Probes.

The flags are mutually exclusive so if you are using real-time Emissive lighting, you must remove the EmissiveIsBlack flag from the material as shown in the example below.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    Material material;

    void Start()
    {
        // Remove the EmissiveIsBlack flag from material:
        MaterialGlobalIlluminationFlags flags = material.globalIlluminationFlags;
        flags &= ~MaterialGlobalIlluminationFlags.EmissiveIsBlack;
        material.globalIlluminationFlags = flags;
    }
}
```

Additional resources: Material.globalIlluminationFlags.EmissiveIsBlack.
