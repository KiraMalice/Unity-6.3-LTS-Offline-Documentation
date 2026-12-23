---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color-gamma.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color-gamma.html"
source_sha256: 4bbb01b0383517cbdb19f072b7931412c90cd109146ba79271bbf7f65d9a270a
---

# [Color](Color.md).gamma

## Declaration

```csharp
public Color gamma;
```

### Description

A version of the color that has had the gamma curve applied.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Color newColor = new Color(0.3f, 0.4f, 0.6f);
        print(newColor.gamma);
    }
}
```
