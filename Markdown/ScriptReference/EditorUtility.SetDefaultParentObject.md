---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.SetDefaultParentObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.SetDefaultParentObject.html"
source_sha256: 0b430b717e2e212fd0f6434549c8583a8cce1db299a95183634045c43acf36f4
---

# [EditorUtility](EditorUtility.md).SetDefaultParentObject

## Declaration

```csharp
public static void SetDefaultParentObject(GameObject defaultParentObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| defaultParentObject | The GameObject to set as the default parent object. |

### Description

Sets the default parent object for the active Scene.

When a GameObject is created or dragged into the Scene, the GameObject is automatically parented by the default parent. The default parent object can be set per scene.  
  
Additional resources: [EditorUtility.ClearDefaultParentObject](EditorUtility.ClearDefaultParentObject.md).
