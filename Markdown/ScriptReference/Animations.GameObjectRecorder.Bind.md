---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GameObjectRecorder.Bind.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GameObjectRecorder.Bind.html"
source_sha256: 5f22502e5ca3c88afd2adb8248b519bc18f3ee4c03845816111f66722d57e359
---

# [GameObjectRecorder](Animations.GameObjectRecorder.md).Bind

## Declaration

```csharp
public void Bind(EditorCurveBinding binding);
```

### Parameters

| Parameter | Description |
| --- | --- |
| binding | The binding definition. |

### Description

Binds a GameObject's property as defined by [EditorCurveBinding](EditorCurveBinding.md).

Use this function to bind a specific GameObject's property. The binding is defined in [EditorCurveBinding](EditorCurveBinding.md). See the following example on binding the `MeshRenderer.m_Enabled` property.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        var recorder = new GameObjectRecorder(gameObject);

        // Add a binding on the position on X axis.
        EditorCurveBinding binding = EditorCurveBinding.FloatCurve("", typeof(Transform), "m_LocalPosition.x");
        recorder.Bind(binding);

        // Add a binding on the activation of the MeshRenderer component.
        binding = EditorCurveBinding.FloatCurve("", typeof(MeshRenderer), "m_Enabled");
        recorder.Bind(binding);
    }
}
```
