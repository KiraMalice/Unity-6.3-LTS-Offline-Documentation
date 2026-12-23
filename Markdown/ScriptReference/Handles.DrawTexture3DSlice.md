---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.DrawTexture3DSlice.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.DrawTexture3DSlice.html"
source_sha256: 810b2824e42e79f37fd3076ee979f3e9744cda03d5bcf5d96afbb078ce780035
---

# [Handles](Handles.md).DrawTexture3DSlice

## Declaration

```csharp
public static void DrawTexture3DSlice(Texture texture,
Vector3 slicePositions,
FilterMode filterMode = FilterMode.Bilinear,
bool useColorRamp = false,
Gradient customColorRamp = null);
```

### Parameters

| Parameter | Description |
| --- | --- |
| texture | The volumetric texture to draw. |
| slicePositions | The positions of the texture sampling planes. |
| filterMode | Sets the texture filtering mode to use. |
| useColorRamp | Enables color ramp visualization. |
| customColorRamp | The custom gradient that Unity uses as a color ramp. If this is not specified, Unity uses [Google Turbo color ramp](https://ai.googleblog.com/2019/08/turbo-improved-rainbow-colormap-for.html). |

### Description

Draws a 3D texture using Slice rendering mode in 3D space.

![](../../StaticFiles/ScriptRefImages/3DTextureHandleHeadSlice.png)
  
*Head scan rendered in slice mode with a custom gradient.*

```csharp
using UnityEditor;
using UnityEngine;

[ExecuteInEditMode]
public class Reference : MonoBehaviour
{
    public Texture3D texture;
    public Vector3 slicePositions;
    public FilterMode filterMode;
    public bool useColorRamp;
    public bool useCustomColorRamp;

    // We should initialize this gradient before using it as a custom color ramp
    public Gradient customColorRampGradient;
}

[CanEditMultipleObjects]
[CustomEditor(typeof(Reference))]
public class Handle : Editor
{
    private void OnSceneViewGUI(SceneView sv)
    {
        Object[] objects = targets;
        foreach (var obj in objects)
        {
            Reference reference = obj as Reference;
            if (reference != null && reference.texture != null)
            {
                Handles.matrix = reference.transform.localToWorldMatrix;
                Handles.DrawTexture3DSlice(reference.texture, reference.slicePositions, reference.filterMode,
                    reference.useColorRamp, reference.useCustomColorRamp ? reference.customColorRampGradient : null);
            }
        }
    }

    void OnEnable()
    {
        SceneView.duringSceneGui += OnSceneViewGUI;
    }

    void OnDisable()
    {
        SceneView.duringSceneGui -= OnSceneViewGUI;
    }
}
```

Additional resources: [Handles.DrawTexture3DSDF](Handles.DrawTexture3DSDF.md), [Handles.DrawTexture3DVolume](Handles.DrawTexture3DVolume.md), [Texture3D](Texture3D.md), [Gradient](Gradient.md).
