---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderSettings-ambientLight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderSettings-ambientLight.html"
source_sha256: d09ecabaa94dfc8da450dfed78fcabf936d1024751630c950d5273d214b783be
---

# [RenderSettings](RenderSettings.md).ambientLight

## Declaration

```csharp
public static Color ambientLight;
```

### Description

Flat ambient lighting color.

Flat ambient lighting mode uses color. It has the same value as [ambientSkyColor](RenderSettings-ambientSkyColor.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void  Start()
    {
        // Make the ambient lighting red
        RenderSettings.ambientLight = Color.red;
    }
}
```

Additional resources: [ambientMode](RenderSettings-ambientMode.md), [The Lighting window](../Manual/lighting-window.md).
