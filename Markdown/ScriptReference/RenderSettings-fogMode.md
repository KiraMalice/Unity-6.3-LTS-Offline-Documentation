---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderSettings-fogMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderSettings-fogMode.html"
source_sha256: 975815f6175d585bbaa795dc5b4ee4dd1c0454db2acf4fb237072d17d6c70482
---

# [RenderSettings](RenderSettings.md).fogMode

## Declaration

```csharp
public static FogMode fogMode;
```

### Description

Fog mode to use.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        // Use linear fog
        RenderSettings.fogMode = FogMode.Linear;
    }
}
```

Additional resources: [RenderSettings.fog](RenderSettings-fog.md).
