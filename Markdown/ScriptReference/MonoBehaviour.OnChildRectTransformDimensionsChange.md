---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnChildRectTransformDimensionsChange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnChildRectTransformDimensionsChange.html"
source_sha256: af3eaf7e75f9b46a57ae0d4cf3b5dc970525431b7efbff4de15ce623676a7f32
---

# [MonoBehaviour](MonoBehaviour.md).OnChildRectTransformDimensionsChange()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Called when a child RectTransform's dimensions change.

Sent to the parent [RectTransform](RectTransform.md) when the dimensions of an immediate child RectTransform change.
Use it in UI hierarchies where layouts need to respond dynamically to size changes.  
  
**Important:** This message is only sent if the parent [RectTransform.sendChildDimensionsChange](RectTransform-sendChildDimensionsChange.md) property is set to `true`. If this property is `false`, the parent will not receive the callback even when a child changes size.

```csharp
using UnityEngine;

[RequireComponent(typeof(RectTransform))]
public class OnChildRectTransformDimensionsChangeExample : MonoBehaviour
{
    RectTransform rt;

    void OnEnable()
    {
        if (rt == null)
            rt = GetComponent<RectTransform>();

        rt.sendChildDimensionsChange = true;
    }

    void OnDisable()
    {
        rt.sendChildDimensionsChange = false;
    }

    void OnChildRectTransformDimensionsChange()
    {
        Debug.Log("A child RectTransform has changed dimensions.");
    }
}
```
