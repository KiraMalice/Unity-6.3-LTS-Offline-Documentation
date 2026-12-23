---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gradient.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gradient.html"
source_sha256: 09a89249cf341c056cedb5163dd8511c2b5aee7a5f9e61548c2274315dbd1e65
---

# Gradient

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents a Gradient used for animating colors.

Gradients allow animating or interpolating colors by having several "color keys" and "alpha keys". Color keys and alpha keys are separate, and each key has a time specified for it, ranging from 0.0 (0%) to 1.0 (100%). Note that the alpha and colors keys will be automatically sorted by time value and that it is ensured to always have a minimum of 2 color keys and 2 alpha keys.  
  
How the colors are interpolated between the keys is controlled by [GradientMode](GradientMode.md).  
  
Public Gradient variables used in scripts automatically display the gradient editor in the inspector window. [GradientUsageAttribute](GradientUsageAttribute.md) allows specifying whether the gradient colors should be high dynamic range for editing.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        var gradient = new Gradient();

        // Blend color from red at 0% to blue at 100%
        var colors = new GradientColorKey[2];
        colors[0] = new GradientColorKey(Color.red, 0.0f);
        colors[1] = new GradientColorKey(Color.blue, 1.0f);

        // Blend alpha from opaque at 0% to transparent at 100%
        var alphas = new GradientAlphaKey[2];
        alphas[0] = new GradientAlphaKey(1.0f, 0.0f);
        alphas[1] = new GradientAlphaKey(0.0f, 1.0f);

        gradient.SetKeys(colors, alphas);

        // What's the color at the relative time 0.25 (25%) ?
        Debug.Log(gradient.Evaluate(0.25f));
    }
}
```

Additional resources: [GradientColorKey](GradientColorKey.md), [GradientAlphaKey](GradientAlphaKey.md), [SerializedProperty.gradientValue](SerializedProperty-gradientValue.md).

### Properties

| Property | Description |
| --- | --- |
| [alphaKeyCount](Gradient-alphaKeyCount.md) | The number of alpha keys defined in the gradient. |
| [alphaKeys](Gradient-alphaKeys.md) | All alpha keys defined in the gradient. |
| [colorKeyCount](Gradient-colorKeyCount.md) | The number of color keys defined in the gradient. |
| [colorKeys](Gradient-colorKeys.md) | All color keys defined in the gradient. |
| [colorSpace](Gradient-colorSpace.md) | Indicates the color space that the gradient color keys are using. |
| [mode](Gradient-mode.md) | Controls how the gradient colors are interpolated. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Gradient](Gradient-ctor.md) | Create a new Gradient object. |

### Public Methods

| Method | Description |
| --- | --- |
| [Evaluate](Gradient.Evaluate.md) | Calculate color at a given time. |
| [GetAlphaKeys](Gradient.GetAlphaKeys.md) | Get all the alpha keys assigned to the gradient. |
| [GetColorKeys](Gradient.GetColorKeys.md) | Get all the color keys assigned to the gradient. |
| [SetAlphaKeys](Gradient.SetAlphaKeys.md) | Setup gradient with an array of alpha keys. |
| [SetColorKeys](Gradient.SetColorKeys.md) | Setup gradient with an array of color keys. |
| [SetKeys](Gradient.SetKeys.md) | Setup Gradient with an array of color keys and alpha keys. |
