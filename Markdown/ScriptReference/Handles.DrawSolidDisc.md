---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.DrawSolidDisc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.DrawSolidDisc.html"
source_sha256: 851ef666c69945b58649b13c550c9598386fed33a37d1265dd6925345ffa8466
---

# [Handles](Handles.md).DrawSolidDisc

## Declaration

```csharp
public static void DrawSolidDisc(Vector3 center,
Vector3 normal,
float radius);
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | The center of the disc. |
| normal | The normal of the disc. |
| radius | The radius of the disc.  **Note:** Use HandleUtility.GetHandleSize where you might want to have constant screen-sized handles. |

### Description

Draw a solid flat disc in 3D space.

![](../../StaticFiles/ScriptRefImages/DrawSolidDisc.png)
  
*Solid Disc in the Scene View.*
