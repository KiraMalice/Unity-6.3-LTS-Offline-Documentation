---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.UpdateGlobalShaderProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.UpdateGlobalShaderProperties.html"
source_sha256: c89246f2c1dd44a211eaca18a5378e4799a8553f4a3dfd962492352d252c8809
---

# [EditorUtility](EditorUtility.md).UpdateGlobalShaderProperties

## Declaration

```csharp
public static void UpdateGlobalShaderProperties(float time);
```

### Parameters

| Parameter | Description |
| --- | --- |
| time | Time to use. -1 to disable. |

### Description

Updates the global shader properties to use when rendering.

If the Editor is not in Play Mode, [Graphics.Blit](Graphics.Blit.md) will not normally take time into consideration. Setting the internal time and updating the global shader properties before doing a Blit will use the custom time value when performing the Blit operation.  
  
Additional resources: [EditorUtility.SetCameraAnimateMaterialsTime](EditorUtility.SetCameraAnimateMaterialsTime.md) [EditorUtility.SetCameraAnimateMaterials](EditorUtility.SetCameraAnimateMaterials.md).
