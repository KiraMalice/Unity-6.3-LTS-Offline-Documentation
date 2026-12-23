---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.PickGameObjectCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.PickGameObjectCallback.html"
source_sha256: 8e395b028442ef704a900cee91d0d3222af46f12e59afa51af068d9654b5e75e
---

# [HandleUtility](HandleUtility.md).PickGameObjectCallback

## Declaration

```csharp
public delegate GameObject PickGameObjectCallback(Camera cam,
int layers,
Vector2 position,
GameObject[] ignore,
GameObject[] filter,
out int materialIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cam | The camera with which to render pickable objects. |
| layers | A layer mask specifying what layers to consider valid for picking. See also [Camera.cullingMask](Camera-cullingMask.md). |
| position | A position in GUI coordinates. The top-left of the window is (0,0), and the bottom-right is (Screen.width, Screen.height). |
| ignore | An array of GameObjects that will not be considered when selecting the nearest GameObject. |
| filter | An array of GameObjects that will be tested for picking intersection. If this argument is not null, only GameObjects in the filter array will be selected. |
| materialIndex | Returns the index of the Renderer component in the material array that is closest to the specified position. If the picked object does not contain a MeshRenderer, or the picking intersection does not fall within a mesh boundary, this returns -1. |

### Description

This is the method definition for [pickGameObjectCustomPasses](HandleUtility-pickGameObjectCustomPasses.md).
