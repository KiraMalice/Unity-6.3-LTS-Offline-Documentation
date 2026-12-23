---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectTransform-sendChildDimensionsChange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectTransform-sendChildDimensionsChange.html"
source_sha256: 751014fa254c4b5461c5b9091d8c35f7068f13c7fc4d5d44b5e681accec1a1e8
---

# [RectTransform](RectTransform.md).sendChildDimensionsChange

## Declaration

```csharp
public bool sendChildDimensionsChange;
```

### Description

Whether the RectTransform notifies components when a child RectTransform changes dimensions.

If true, this RectTransform calls [MonoBehaviour.OnChildRectTransformDimensionsChange](MonoBehaviour.OnChildRectTransformDimensionsChange.md) on all components attached to the same GameObject when any of its child RectTransforms change dimensions.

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
