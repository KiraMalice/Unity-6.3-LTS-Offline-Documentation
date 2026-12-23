---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.DrawTexture3DSDF.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.DrawTexture3DSDF.html"
source_sha256: 894800793e30daba1cd07882d0dd85372c5f7f3ba334cd85a84eb3b9d1b98eef
---

# [Handles](Handles.md).DrawTexture3DSDF

## Declaration

```csharp
public static void DrawTexture3DSDF(Texture texture,
float stepScale = 1.0f,
float surfaceOffset = 0.0f,
Gradient customColorRamp = null);
```

### Parameters

| Parameter | Description |
| --- | --- |
| texture | The volumetric texture to draw. |
| stepScale | The number by which to multiply the ray step size. The ray step size is the distance between 2 neighboring pixels. The default value is 1. |
| surfaceOffset | The intensity of the pixels at which the surface is rendered. When this value is positive, Unity will expand the rendered surface. When this value is negative, Unity will render empty space as a surface, and a surface as empty space. The default value is 0. |
| customColorRamp | The custom gradient that Unity uses as a color ramp. If this is not specified, Unity uses [Google Turbo color ramp](https://ai.googleblog.com/2019/08/turbo-improved-rainbow-colormap-for.html). |

### Description

Draws a 3D texture using Signed Distance Field rendering mode in 3D space.

This visualization mode supports only non-directional Signed Distance Fields.  
  
![](../../StaticFiles/ScriptRefImages/3DTextureHandleCorridorSDF.png)  
*Corridor SDF visualized using Google Turbo color ramp.*

```csharp
using UnityEditor;
using UnityEngine;

[ExecuteInEditMode]
public class Reference : MonoBehaviour
{
    public Texture3D texture;
    public float stepScale = 1;
    public float surfaceOffset;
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
                Handles.DrawTexture3DSDF(reference.texture, reference.stepScale, reference.surfaceOffset,
                    reference.useCustomColorRamp ? reference.customColorRampGradient : null);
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

Additional resources: [Handles.DrawTexture3DSlice](Handles.DrawTexture3DSlice.md), [Handles.DrawTexture3DVolume](Handles.DrawTexture3DVolume.md), [Texture3D](Texture3D.md), [Gradient](Gradient.md).
