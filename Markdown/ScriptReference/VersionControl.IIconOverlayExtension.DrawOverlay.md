---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.IIconOverlayExtension.DrawOverlay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.IIconOverlayExtension.DrawOverlay.html"
source_sha256: f30c90dc4b55ddc974c95f74913c9a3a4240144f5f8058ea1bb1708bd665a897
---

# [IIconOverlayExtension](VersionControl.IIconOverlayExtension.md).DrawOverlay

## Declaration

```csharp
public void DrawOverlay(string assetPath,
VersionControl.IconOverlayType type,
Rect rect);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | Asset path. |
| type | Icon overlay type. |
| rect | Icon bounding box. |

### Description

Draws icon overlay.

Unity calls this method after drawing an asset icon.

```csharp
using UnityEditor.VersionControl;
using UnityEngine;

[VersionControl("Custom")]
public class CustomVersionControlObject : VersionControlObject, IIconOverlayExtension
{
    static Texture2D s_Icon;

    static Texture2D GetIcon()
    {
        if (s_Icon == null)
        {
            s_Icon = new Texture2D(8, 8);
            for (var y = 0; y < s_Icon.height; ++y)
            {
                for (var x = 0; x < s_Icon.width; ++x)
                {
                    var border = y == 0 || y == s_Icon.height - 1 || x == 0 || x == s_Icon.width - 1;
                    var color = border ? Color.white : Color.red;
                    s_Icon.SetPixel(x, y, color);
                }
            }
            s_Icon.Apply();
        }
        return s_Icon;
    }

    public void DrawOverlay(string assetPath, IconOverlayType type, Rect rect)
    {
        var topLeft = new Rect(rect.x, rect.y, 8, 8);
        var icon = GetIcon();
        GUI.DrawTexture(topLeft, icon);
    }
}
```

Additional resources: [IIconOverlayExtension](VersionControl.IIconOverlayExtension.md), [VersionControlObject](VersionControl.VersionControlObject.md), [IconOverlayType](VersionControl.IconOverlayType.md).
