---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScreenOrientation.AutoRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScreenOrientation.AutoRotation.html"
source_sha256: bdcd7d4846694a7bcd53a68218ed44af90b667e1b96c74ee5892785ce7b62153
---

# [ScreenOrientation](ScreenOrientation.md).AutoRotation

## Declaration

```csharp

```

### Description

Autorotates the screen as necessary toward any of the enabled orientations.

When you assign ScreenOrientation.AutoRotation to the [Screen.orientation](Screen-orientation.md) property, the screen autorotates so that the bottom of the image points downwards.
To set permitted orientations, use the following properties:

- [Screen.autorotateToLandscapeLeft](Screen-autorotateToLandscapeLeft.md)
- [Screen.autorotateToLandscapeRight](Screen-autorotateToLandscapeRight.md)
- [Screen.autorotateToPortrait](Screen-autorotateToPortrait.md)
- [Screen.autorotateToPortraitUpsideDown](Screen-autorotateToPortraitUpsideDown.md)

You can set a combination of orientations.
For example, you can set [Screen.autorotateToPortrait](Screen-autorotateToPortrait.md) and [Screen.autorotateToPortraitUpsideDown](Screen-autorotateToPortraitUpsideDown.md) to true whilst setting [Screen.autorotateToLandscapeLeft](Screen-autorotateToLandscapeLeft.md) and [Screen.autorotateToLandscapeRight](Screen-autorotateToLandscapeRight.md) to false. In this case, the autorotation never chooses either of the landscape options.  
  
**Note**: On Android and iOS platforms, you must set at least one orientation property for autorotation to true. Make sure to set the remaining properties to false.  
  
WebGL builds only support autorotation on the mobile Chrome browser, and only allows orienting to a subset of combinations, these are:

- Individual orientations
- Opposite pairs of orientations
- All four of the above orientations.

If another combination is set, autorotation defaults to all four orientations.  
**Note:** Autorotation on WebGL only works in full-screen mode.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Screen.autorotateToPortrait = true;

        Screen.autorotateToPortraitUpsideDown = true;

        Screen.autorotateToLandscapeLeft = false;

        Screen.autorotateToLandscapeRight = false;

        Screen.orientation = ScreenOrientation.AutoRotation;
    }
}
```

Additional resources: [Screen.orientation](Screen-orientation.md).
