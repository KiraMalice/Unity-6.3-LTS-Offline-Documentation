---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetPass.html"
source_sha256: 511274cbfb1c72cd3456934b0c49960e4d934300c403ba999b7ce756805e304e
---

# [Material](Material.md).SetPass

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool SetPass(int pass);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pass | Shader pass number to setup. |

### Returns

**bool**
If false is returned, no rendering should be done.

### Description

Activate the given `pass` for rendering.

Pass indices start from zero and go up to (but not including) [passCount](Material-passCount.md).  
  
This is mostly used in direct drawing code.
For example, drawing 3D primitives with [GL.Begin](GL.Begin.md), [GL.End](GL.End.md), and also drawing meshes using [Graphics.DrawMeshNow](Graphics.DrawMeshNow.md).  
  
If SetPass returns false, you should not render anything. This is typically the case for
special pass types that aren't meant for rendering, like [GrabPass](../Manual/SL-GrabPass.md).

```csharp
using UnityEngine;

// A script that when attached to the camera, makes the resulting
// colors inverted. See its effect in play mode.
public class ExampleClass : MonoBehaviour
{
    private Material mat;

    // Will be called from camera after regular rendering is done.
    public void OnPostRender()
    {
        if (!mat)
        {
            // Unity has a built-in shader that is useful for drawing
            // simple colored things. In this case, we just want to use
            // a blend mode that inverts destination colors.
            Shader shader = Shader.Find("Hidden/Internal-Colored");
            mat = new Material(shader);
            mat.hideFlags = HideFlags.HideAndDontSave;
            // Set blend mode to invert destination colors.
            mat.SetInt("_SrcBlend", (int)UnityEngine.Rendering.BlendMode.OneMinusDstColor);
            mat.SetInt("_DstBlend", (int)UnityEngine.Rendering.BlendMode.Zero);
            // Turn off backface culling, depth writes, depth test.
            mat.SetInt("_Cull", (int)UnityEngine.Rendering.CullMode.Off);
            mat.SetInt("_ZWrite", 0);
            mat.SetInt("_ZTest", (int)UnityEngine.Rendering.CompareFunction.Always);
        }

        GL.PushMatrix();
        GL.LoadOrtho();

        // activate the first shader pass (in this case we know it is the only pass)
        mat.SetPass(0);
        // draw a quad over whole screen
        GL.Begin(GL.QUADS);
        GL.Vertex3(0, 0, 0);
        GL.Vertex3(1, 0, 0);
        GL.Vertex3(1, 1, 0);
        GL.Vertex3(0, 1, 0);
        GL.End();

        GL.PopMatrix();
    }
}
```

Additional resources: [passCount](Material-passCount.md) property, [GL](GL.md) class, [ShaderLab documentation](../Manual/Shaders.md).
