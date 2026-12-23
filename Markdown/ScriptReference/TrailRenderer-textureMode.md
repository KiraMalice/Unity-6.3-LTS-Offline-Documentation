---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrailRenderer-textureMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrailRenderer-textureMode.html"
source_sha256: 3c0ca72e143a54a8e0e5cd92303e4ba63e8e3bfcafcf6604963cd58ac3d4c072
---

# [TrailRenderer](TrailRenderer.md).textureMode

[Switch to Manual](../Manual/class-TrailRenderer.md "Go to TrailRenderer Component in the Manual")

## Declaration

```csharp
public LineTextureMode textureMode;
```

### Description

Choose whether the U coordinate of the trail texture is tiled or stretched.

Stretching maps the texture along the trail with no repeats. Tiling maps the texture along the trail with repeats every world unit. To change the repeat rate, use [TrailRenderer.textureScale](TrailRenderer-textureScale.md) or [Material.SetTextureScale](Material.SetTextureScale.md).

```csharp
using UnityEditor;
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(TrailRenderer))]
public class ExampleClass : MonoBehaviour
{
    public LineTextureMode textureMode = LineTextureMode.Stretch;
    public float textureScale = 1.0f;
    private TrailRenderer tr;

    void Start()
    {
        tr = GetComponent<TrailRenderer>();
        tr.material = new Material(Shader.Find("Sprites/Default"));
    }

    void Update()
    {
        tr.textureMode = textureMode;
        tr.textureScale = new Vector2(textureScale, 1.0f);
        tr.transform.position = new Vector3(Mathf.Sin(Time.time * 1.51f) * 7.0f, Mathf.Cos(Time.time * 1.27f) * 4.0f, 0.0f);
    }

    void OnGUI()
    {
        textureMode = GUI.Toggle(new Rect(25, 25, 200, 30), textureMode == LineTextureMode.Tile, "Tiled") ? LineTextureMode.Tile : LineTextureMode.Stretch;

        GUI.Label(new Rect(25, 60, 200, 30), "Tile Amount");
        textureScale = GUI.HorizontalSlider(new Rect(125, 65, 200, 30), textureScale, 0.1f, 4.0f);
    }
}
```
