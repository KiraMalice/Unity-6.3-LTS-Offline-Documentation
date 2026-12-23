---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Random-value.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Random-value.html"
source_sha256: 39dbbb73b92c7013bf0740ea390c3ac385786ba2f36d13f98d99276602fc0e89
---

# [Random](Random.md).value

[Switch to Manual](../Manual/class-Random.md "Go to Random Component in the Manual")

## Declaration

```csharp
public static float value;
```

### Description

Returns a random float within [0.0..1.0] (range is inclusive) (Read Only).

**Important**: Both the lower and upper bounds are **inclusive**. Any given float value between 0.0 and 1.0, *including both 0.0 and 1.0*, will appear on average approximately once every ten million random samples.  
  
See [Random](Random.md) for more examples of how `UnityEngine.Random` may be different from other random number generators.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Color randomColor = RandomColor();
    }

    // Generate a random color value.
    Color RandomColor()
    {
        // A different random value is used for each color component (if
        // the same is used for R, G and B, a shade of grey is produced).
        return new Color(Random.value, Random.value, Random.value);
    }
}
```
