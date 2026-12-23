---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-eventMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-eventMask.html"
source_sha256: ce14b0a4e3090755023488f943228975293c5116bb3eb6dbb47449e9bce4277c
---

# [Camera](Camera.md).eventMask

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public int eventMask;
```

### Description

Mask to select which layers can trigger events on the camera.

Just as the camera's `cullingMask` determines if the camera is able to see the [GameObject](GameObject.md), the event mask determines whether the [GameObject](GameObject.md) is able to receive mouse events.
Only objects visible by the camera and whose `layerMask` overlaps with the camera's `eventMask` will be able to receive OnMouseXXX events.
Setting this mask to zero will improve performance and is recommended if you don't use OnMouseXXX events.
See [Layers](../Manual/Layers.md) for more information.  
  
Additional resources: [MonoBehaviour.OnMouseEnter](MonoBehaviour.OnMouseEnter.md), [MonoBehaviour.OnMouseExit](MonoBehaviour.OnMouseExit.md), [MonoBehaviour.OnMouseOver](MonoBehaviour.OnMouseOver.md),
[MonoBehaviour.OnMouseDown](MonoBehaviour.OnMouseDown.md), [MonoBehaviour.OnMouseOver](MonoBehaviour.OnMouseOver.md), [MonoBehaviour.OnMouseUp](MonoBehaviour.OnMouseUp.md),
[MonoBehaviour.OnMouseDrag](MonoBehaviour.OnMouseDrag.md), [MonoBehaviour.OnMouseUpAsButton](MonoBehaviour.OnMouseUpAsButton.md).
