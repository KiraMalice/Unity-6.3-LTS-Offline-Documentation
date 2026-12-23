---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-touchCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-touchCount.html"
source_sha256: a7dcda247292f30cb1564b9532890df7c1118ad911ed4d8abbcc1d4ab73203c5
---

# [Input](Input.md).touchCount

## Declaration

```csharp
public static int touchCount;
```

### Description

Number of touches. Guaranteed not to change throughout the frame. (Read Only)

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Update()
    {
        if (Input.touchCount > 0)
        {
            print(Input.touchCount);
        }
    }
}
```
