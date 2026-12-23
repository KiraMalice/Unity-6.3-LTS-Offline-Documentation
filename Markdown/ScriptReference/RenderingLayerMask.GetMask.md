---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderingLayerMask.GetMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderingLayerMask.GetMask.html"
source_sha256: e8ca20910a63b02c4d0721eac1c3565e3de8b7dc55c49884b888c67f9087c9e9
---

# [RenderingLayerMask](RenderingLayerMask.md).GetMask

## Declaration

```csharp
public static uint GetMask(params string[] renderingLayerNames);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderingLayerNames | List of layer names to convert to a rendering layer mask. |

### Returns

**uint**
The rendering layer mask created from the `renderingLayerNames`.

### Description

Given a set of rendering layer names as defined in the [Tags and Layers manager](../Manual/class-TagManager.md), returns the equivalent rendering layer mask for all of them.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    void Start()
    {
        Debug.Log(RenderingLayerMask.GetMask("UserLayerA", "UserLayerB"));
    }
}
```

**Note:** Suppose `UserLayerA` and `UserLayerB` are the tenth and eleventh layers.
These will have a Rendering Layer values of 10 and 11. To obtain their layer mask value
their names can be passed into [GetMask](RenderingLayerMask.GetMask.md). The argument can either be a
list of their names or an array of strings storing their names. In this case the
return value will be 2^10 + 2^11 = 3072.

---

## Declaration

```csharp
public static uint GetMask(ReadOnlySpan<string> renderingLayerNames);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderingLayerNames | Span of layer names to convert to a rendering layer mask. |

### Returns

**uint**
The rendering layer mask created from the `renderingLayerNames`.

### Description

Given a set of rendering layer names as defined in the [Tags and Layers manager](../Manual/class-TagManager.md), returns the equivalent rendering layer mask for all of them.

```csharp
using System;
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    [SerializeField] string[] renderingLayerNames = { "UserLayerA", "UserLayerB" };

    void Start()
    {
        Debug.Log(RenderingLayerMask.GetMask(new ReadOnlySpan<string>(renderingLayerNames)));
    }
}
```
