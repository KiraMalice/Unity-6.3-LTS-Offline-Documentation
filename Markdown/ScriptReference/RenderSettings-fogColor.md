---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderSettings-fogColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderSettings-fogColor.html"
source_sha256: cc0631c4ef299da9849d2275790e720e59ea34a77ef788f143b9a4e935cec97b
---

# [RenderSettings](RenderSettings.md).fogColor

## Declaration

```csharp
public static Color fogColor;
```

### Description

The color of the fog.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        // Set the fog color to be blue
        RenderSettings.fogColor = Color.blue;

        // And enable fog
        RenderSettings.fog = true;
    }
}
```
