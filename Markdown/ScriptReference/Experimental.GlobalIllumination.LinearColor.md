---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GlobalIllumination.LinearColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GlobalIllumination.LinearColor.html"
source_sha256: bc86cd05e7ac9a343ea7ef42daa93ebf0ca2d815e60ba12525681836320c68eb
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# LinearColor

struct in
UnityEngine.Experimental.GlobalIllumination

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Contains normalized linear color values for red, green, blue in the range of 0 to 1, and an additional intensity value.

Additional resources: [Color](Color.md)

```csharp
using UnityEngine;
using UnityEngine.Experimental.GlobalIllumination;

public class LinearColorExample : MonoBehaviour
{
    void Start()
    {
        // Initialize by setting each component
        LinearColor linearColor = default(LinearColor);
        linearColor.red = 1f;
        linearColor.green = 0.5f;
        linearColor.blue = 0f;
        linearColor.intensity = 16f;

        // Get normalized linear color from UnityEngine.Color
        // The conversion doesn't take the alpha component into account
        LinearColor covertedColor = LinearColor.Convert(new Color(1f, 0.5f, 0f, 0.5f), intensity : 16f);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [blue](Experimental.GlobalIllumination.LinearColor-blue.md) | The blue component in the range of 0.0 to 1.0. |
| [green](Experimental.GlobalIllumination.LinearColor-green.md) | The green component in the range of 0.0 to 1.0. |
| [intensity](Experimental.GlobalIllumination.LinearColor-intensity.md) | The intensity value used to scale the red, green and blue component. |
| [red](Experimental.GlobalIllumination.LinearColor-red.md) | The red component in the range of 0.0 to 1.0. |

### Static Methods

| Method | Description |
| --- | --- |
| [Black](Experimental.GlobalIllumination.LinearColor.Black.md) | Returns a black color. |
| [Convert](Experimental.GlobalIllumination.LinearColor.Convert.md) | Converts a Light's color value to a normalized linear color value, automatically handling gamma conversion if necessary. |
