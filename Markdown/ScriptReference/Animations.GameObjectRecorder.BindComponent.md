---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GameObjectRecorder.BindComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GameObjectRecorder.BindComponent.html"
source_sha256: c6260a698251b2f67c2a9b8090f650e313b2c07f5e4ace2b26cc989d9ed75bf4
---

# [GameObjectRecorder](Animations.GameObjectRecorder.md).BindComponent

## Declaration

```csharp
public void BindComponent(Component component);
```

### Parameters

| Parameter | Description |
| --- | --- |
| component | The component to bind. |

### Description

Adds bindings for all the properties of **component**.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;

public class BindComponentScript : MonoBehaviour
{
    void Start()
    {
        var recorder = new GameObjectRecorder(gameObject);

        // Add bindings for all the properties of the Transform and BoxCollider components.
        recorder.BindComponent(transform);
        recorder.BindComponent(GetComponent<BoxCollider>());
    }
}
```
